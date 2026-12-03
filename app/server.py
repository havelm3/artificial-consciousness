from __future__ import annotations

import argparse
import json
import math
import subprocess
import threading
import time
from collections import deque
from datetime import datetime, timezone
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
from uuid import uuid4

if __package__:
    from .robotics import evaluate
else:
    from robotics import evaluate

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"
CONFIG = json.loads((ROOT / "config" / "app.json").read_text(encoding="utf-8"))
SENSOR_TTL_S = 2.0


class BrainState:
    def __init__(self) -> None:
        self.lock = threading.RLock()
        self.started = time.monotonic()
        self.chemistry = {name: spec["baseline"] for name, spec in CONFIG["chemistry"].items()}
        self.centers = {name: 0.0 for name in ["thalamus", "vision", "auditory", "amygdala", "hippocampus", "prefrontal", "basal_ganglia", "speech", "motor"]}
        self.sensors = {
            "vision": {
                "r": 0, "g": 0, "b": 0, "luminance": 0, "motion": 0,
                "red_green": 0, "blue_yellow": 0,
            },
            "audio": {"rms": 0, "onset": 0, "low": 0, "mid": 0, "high": 0},
        }
        self.sensor_times: dict[tuple[str, str], float] = {}
        self.audio_timing: dict[str, int | float] | None = None
        self.events: deque[dict] = deque(maxlen=300)
        self.action = {"type": "STOP", "confidence": 1.0, "executed": False}
        self.simulation_action: dict | None = None
        self.last_tick = time.monotonic()
        self.log("SYSTEM", "Amy laboratoř spuštěna; hardwarový výstup je vypnutý.")

    def log(self, source: str, message: str, **data: object) -> None:
        with self.lock:
            self.events.appendleft({"time": datetime.now().astimezone().isoformat(timespec="seconds"), "source": source, "message": message, "data": data})

    @staticmethod
    def clamp(value: float) -> float:
        return max(0.0, min(1.0, value))

    def fresh_signal(self, kind: str, channel: str, now: float) -> float:
        received = self.sensor_times.get((kind, channel))
        if received is None or now - received > SENSOR_TTL_S:
            return 0.0
        return self.sensors[kind][channel]

    def tick(self) -> None:
        with self.lock:
            now = time.monotonic()
            dt = min(2.0, now - self.last_tick)
            self.last_tick = now
            for name, spec in CONFIG["chemistry"].items():
                value = self.chemistry[name]
                self.chemistry[name] = self.clamp(value + (spec["baseline"] - value) * spec["decay"] * dt)
            vision = self.sensors["vision"]
            motion = self.fresh_signal("vision", "motion", now)
            audio = self.fresh_signal("audio", "rms", now)
            onset = self.fresh_signal("audio", "onset", now)
            chroma = min(1.0, (abs(float(vision.get("red_green", 0))) + abs(float(vision.get("blue_yellow", 0)))) / 2)
            threat = self.clamp(max(0.0, motion - 0.58) * 1.6 + max(0.0, audio - 0.72) * 0.6 + max(0.0, onset - 0.62) * 0.7)
            self.centers["vision"] = self.clamp(motion * 0.65 + chroma * 0.35)
            self.centers["auditory"] = self.clamp(audio * 0.55 + onset * 0.45)
            self.centers["thalamus"] = self.clamp((self.centers["vision"] + self.centers["auditory"]) / 2)
            self.centers["amygdala"] += (threat - self.centers["amygdala"]) * min(1, dt * 2)
            self.centers["prefrontal"] = self.clamp(0.25 + self.chemistry["acetylcholine"] * 0.5 - threat * 0.2)
            self.centers["hippocampus"] = self.clamp(0.15 + self.chemistry["acetylcholine"] * 0.35)
            self.centers["basal_ganglia"] = self.clamp(0.2 + self.chemistry["dopamine"] * 0.45)
            if threat > 0.05:
                self.chemistry["cortisol"] = self.clamp(self.chemistry["cortisol"] + threat * dt * 0.12)
                self.chemistry["noradrenaline"] = self.clamp(self.chemistry["noradrenaline"] + threat * dt * 0.16)
                self.action = {"type": "STOP", "confidence": round(0.6 + threat * 0.4, 3), "executed": False}

    def payload(self) -> dict:
        with self.lock:
            self.tick()
            captured = self.last_tick
            sensor_age_ms = {kind: {} for kind in self.sensors}
            for (kind, channel), received in self.sensor_times.items():
                sensor_age_ms[kind][channel] = round(max(0.0, captured - received) * 1000)
            return {
                "schema": "amy-runtime-state-v1",
                "uptime_s": round(captured - self.started, 1),
                "chemistry": self.chemistry.copy(),
                "centers": self.centers.copy(),
                "sensors": {name: values.copy() for name, values in self.sensors.items()},
                "sensor_age_ms": sensor_age_ms,
                "sensor_ttl_ms": round(SENSOR_TTL_S * 1000),
                "audio_timing": self.audio_timing.copy() if self.audio_timing else None,
                "action": self.action.copy(),
                "simulation_action": self.simulation_action.copy() if self.simulation_action else None,
                "events": list(self.events),
                "hardware_output_enabled": False,
            }

    def chemical(self, name: str, operation: str, value: float) -> None:
        with self.lock:
            if name not in self.chemistry:
                raise ValueError("Neznámý chemický kanál")
            before = self.chemistry[name]
            after = value if operation == "set" else before + value
            self.chemistry[name] = self.clamp(after)
            self.log("EXTERNAL", f"{name} {before:.2f} → {self.chemistry[name]:.2f}", operation=operation)

    def sensor(self, kind: str, data: dict) -> None:
        with self.lock:
            if kind not in self.sensors:
                raise ValueError("Neznámý senzor")
            timing = None
            if kind == "audio" and "timing" in data:
                timing = self.parse_audio_timing(data["timing"])
            grid = data.get("grid") if kind == "vision" else None
            if grid is not None:
                if not isinstance(grid, list) or len(grid) != 256 or any(
                    type(value) not in (int, float)
                    or not (-1 if index % 4 < 2 else 0) <= value <= 1
                    for index, value in enumerate(grid)
                ):
                    raise ValueError("Obrazová mřížka musí mít 8 × 8 oblastí po čtyřech kanálech.")
                self.sensors[kind]["grid"] = tuple(grid)
            values = {}
            for key, value in data.items():
                if key != "grid" and key in self.sensors[kind] and type(value) in (int, float) and math.isfinite(value):
                    values[key] = self.clamp(float(value))
            self.sensors[kind].update(values)
            if kind == "audio" and values.keys() & {"low", "mid", "high"}:
                bands = {"low", "mid", "high"}
                self.audio_timing = timing if bands <= values.keys() else None
            received = time.monotonic()
            if grid is not None:
                self.sensor_times["vision", "grid"] = received
            for channel in values:
                self.sensor_times[kind, channel] = received
            if kind == "vision":
                r, g, b = (self.sensors[kind][channel] for channel in ("r", "g", "b"))
                yellow = (r + g) / 2
                self.sensors[kind]["red_green"] = max(-1.0, min(1.0, r - g))
                self.sensors[kind]["blue_yellow"] = max(-1.0, min(1.0, b - yellow))
                self.sensors[kind]["luminance"] = self.clamp(0.2126 * r + 0.7152 * g + 0.0722 * b)

    @staticmethod
    def parse_audio_timing(timing: object) -> dict[str, int | float]:
        if not isinstance(timing, dict):
            raise ValueError("Časování zvuku musí být objekt.")
        rate = timing.get("sample_rate_hz")
        windows = timing.get("window_samples")
        if type(rate) not in (int, float) or not 8000 <= rate <= 384000 or not isinstance(windows, dict):
            raise ValueError("Neplatná vzorkovací frekvence nebo zvuková okna.")
        result = {"sample_rate_hz": rate}
        for band in ("low", "mid", "high"):
            size = windows.get(band)
            if type(size) is not int or not 32 <= size <= 32768 or size & (size - 1):
                raise ValueError(f"Neplatná délka zvukového okna: {band}.")
            result[f"{band}_window_ms"] = size * 1000 / rate
        return result

    def snapshot(self) -> Path:
        directory = ROOT / "snapshots" / "runtime"
        directory.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
        name = f"{timestamp}-{uuid4().hex}.json"
        path = directory / name
        temporary = path.with_suffix(".tmp")
        try:
            temporary.write_text(json.dumps(self.payload(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)
        self.log("SNAPSHOT", f"Uložen {path.relative_to(ROOT)}")
        return path


STATE = BrainState()


def speak(text: str) -> None:
    safe_text = text[:500].replace("'", "''")
    command = "$s=New-Object System.Speech.Synthesis.SpeechSynthesizer; " + f"$s.Volume={int(CONFIG['speech']['volume'])}; $s.Rate={int(CONFIG['speech']['rate'])}; $s.Speak('{safe_text}')"
    subprocess.Popen(["powershell", "-NoProfile", "-Command", "Add-Type -AssemblyName System.Speech; " + command], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB), **kwargs)

    def log_message(self, fmt: str, *args: object) -> None:
        return

    def json_response(self, value: object, status: int = 200) -> None:
        body = json.dumps(value, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def body(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        return json.loads(self.rfile.read(length) or b"{}")

    def do_GET(self) -> None:
        if urlparse(self.path).path == "/api/state":
            self.json_response(STATE.payload())
            return
        super().do_GET()

    def do_POST(self) -> None:
        path = urlparse(self.path).path
        try:
            data = self.body()
            if path == "/api/chemistry":
                STATE.chemical(str(data["chemical"]), str(data.get("operation", "impulse")), float(data["value"]))
            elif path.startswith("/api/sensor/"):
                STATE.sensor(path.rsplit("/", 1)[-1], data)
            elif path == "/api/speak":
                text = str(data.get("text", "")).strip()
                if not text:
                    raise ValueError("Prázdný text")
                STATE.log("SPEECH", text)
                speak(text)
            elif path == "/api/action":
                action = str(data.get("type", "STOP")).upper()
                if action not in {"STOP", "MOVE", "TURN", "LOOK", "SPEAK"}:
                    raise ValueError("Neplatná akce")
                scenario = data.get("simulation", {})
                if not isinstance(scenario, dict):
                    raise ValueError("Simulace musí být objekt.")
                for key in ("human_risk", "inaction_risk", "robot_risk", "human_command"):
                    if key in scenario and type(scenario[key]) is not bool:
                        raise ValueError(f"{key} musí být true nebo false.")
                decision = evaluate(
                    action, human_risk=scenario.get("human_risk"),
                    inaction_risk=scenario.get("inaction_risk"),
                    human_command=scenario.get("human_command", False),
                    robot_risk=scenario.get("robot_risk"),
                )
                with STATE.lock:
                    result = {
                        "type": decision.action, "confidence": 0.0, "executed": False,
                        "requested": action, "law": decision.law, "reason": decision.reason,
                        "warn": decision.warn, "simulation": True,
                    }
                    label = f"Zákon {decision.law}. " if decision.law else ""
                    STATE.log("ACTION", f"Simulace {action} → {decision.action}. {label}{decision.reason}",
                              requested=action, decision=decision.action, law=decision.law,
                              warn=decision.warn, reason=decision.reason, scenario=scenario)
                    STATE.simulation_action = result
                self.json_response({"ok": True, "action": result})
                return
            elif path == "/api/snapshot":
                result = STATE.snapshot()
                self.json_response({"ok": True, "path": str(result.relative_to(ROOT))})
                return
            else:
                self.json_response({"error": "Nenalezeno"}, HTTPStatus.NOT_FOUND)
                return
            self.json_response({"ok": True})
        except (ValueError, KeyError, json.JSONDecodeError) as exc:
            self.json_response({"error": str(exc)}, HTTPStatus.BAD_REQUEST)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default=CONFIG["host"])
    parser.add_argument("--port", type=int, default=CONFIG["port"])
    args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"Amy: http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()


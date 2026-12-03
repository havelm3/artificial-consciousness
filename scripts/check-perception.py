"""Replay a sensory sample through the installed Cognia DPSH runner."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]


def snapshot_values(snapshot):
    if snapshot["schema"] != "amy-runtime-state-v1":
        raise ValueError("Neočekávané schéma snapshotu.")
    vision = snapshot["sensors"]["vision"]
    audio = snapshot["sensors"]["audio"]
    channels = [vision["red_green"], vision["blue_yellow"], vision["motion"],
                audio["onset"], audio["low"], audio["mid"], audio["high"]]
    for index, value in enumerate(channels):
        minimum = -1 if index < 2 else 0
        if type(value) not in (int, float) or not minimum <= value <= 1 or not math.isfinite(value):
            raise ValueError("Senzorická hodnota je mimo rozsah kontraktu.")
    return channels


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin-dir", type=Path, default=Path(os.environ["LOCALAPPDATA"]) / "Programs/Sensory/bin")
    parser.add_argument("--snapshot", type=Path, action="append", help="Repeat in replay order.")
    parser.add_argument("--mute-audio", action="store_true", help="Zero audio channels for a matched control.")
    args = parser.parse_args()
    samples = [[0.7, -0.3, 0.6, 0.5, 0.1, 0.2, 0.3]]
    source = {"kind": "synthetic"}
    if args.snapshot:
        try:
            snapshots = [path.read_bytes() for path in args.snapshot]
            samples = [snapshot_values(json.loads(data)) for data in snapshots]
        except (OSError, ValueError, TypeError, KeyError) as error:
            parser.error(f"Neplatný snapshot: {error}")
        source = {"kind": "runtime-snapshot", "sha256": [hashlib.sha256(data).hexdigest()
                                                          for data in snapshots]}
    if args.mute_audio:
        samples = [values[:3] + [0.0] * 4 for values in samples]
    source["audio_muted"] = args.mute_audio
    interval_ns = 5_000_000
    sample_time = (len(samples) - 1) * interval_ns + 10_000_000
    horizon = sample_time + 10_000_000
    runner = (args.bin_dir / "cognia_system_run.exe").resolve(strict=True)
    run = ROOT / "snapshots/dpsh" / f"amy-perception-{uuid4().hex}"
    run.mkdir(parents=True)

    def write_json(name, data):
        (run / name).write_bytes((json.dumps(data) + "\n").encode())

    def component(name, role):
        return {"path": name, "role": role, "sha256": hashlib.sha256((run / name).read_bytes()).hexdigest()}

    shutil.copyfile(ROOT / "cognia/amy_brain.cognia", run / "brain.cognia")
    write_json("stimulus.json", {"schema": "cognia-artifact-io-engine-v1", "mode": "source"})
    write_json("result.json", {"schema": "cognia-artifact-io-engine-v1", "mode": "sink"})
    write_json("brain.json", {
        "schema": "cognia-dpsh-engine-v1", "network": "AmyFunctionalCenters",
        "backend": "cpu", "seed": 42, "horizon_ns": horizon,
        "inputs": {"sensory": ["colour_red_green", "colour_blue_yellow",
                               "luminance_motion", "audio_onset", "audio_low", "audio_mid", "audio_high"]},
        "outputs": {
            "salience": "Brain.amygdala",
            "audio": {"population": ["Brain.auditory_low", "Brain.auditory_mid", "Brain.auditory_high"],
                      "readout": "spike_count"},
        },
    })
    engines = []
    for engine, config in (("stimulus", "amy-source-v1"), ("brain", "amy-brain-v1"), ("result", "amy-sink-v1")):
        components = [component(f"{engine}.json", "configuration")]
        if engine == "brain":
            components.append(component("brain.cognia", "declaration"))
        engines.append({"id": engine, "config_hash": config, "components": components})
    engines.append({"id": "audio_result", "config_hash": "amy-audio-sink-v1",
                    "components": [component("result.json", "configuration")]})
    write_json("artifacts.json", {"schema": "cognia-system-artifacts-v2", "system": "AmyPerception",
                                  "system_graph_hash": 1105784225539302460, "engines": engines})
    with (run / "input.jsonl").open("w", encoding="utf-8", newline="\n") as stream:
        for index, values in enumerate(samples):
            record = {"schema": "cognia-input-v1", "engine": "stimulus",
                      "time": 1 + index * interval_ns, "values": values}
            stream.write(json.dumps(record) + "\n")
    write_json("input-source.json", source)
    print(run, flush=True)
    result = subprocess.run([
        str(runner), "--system", str(ROOT / "cognia/amy_perception.system.cognia"),
        "--artifact-manifest", "artifacts.json", "--input-stream", "input.jsonl",
        "--sample-at", f"brain@{sample_time}", "--until", str(horizon), "--output-dir", "output",
    ], cwd=run)
    if result.returncode:
        return result.returncode
    records = [json.loads(line) for line in (run / "output/output.jsonl").read_text().splitlines()]
    for engine, width in (("result", 12), ("audio_result", 24)):
        sampled = [row for row in records if row["engine"] == engine and row["time"] == sample_time]
        if len(sampled) != 1 or len(sampled[0]["values"]) != width:
            raise RuntimeError(f"Chybí očekávaný výstup {engine} o šířce {width}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

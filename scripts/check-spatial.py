"""Verify that the native DPSH readout preserves horizontal position."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
SAMPLE_TIME = 10_000_000
HORIZON = 20_000_000
GRAPH_HASH = 5641622804036864733
PLANES = ("red-green", "blue-yellow", "luminance", "motion")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin-dir", type=Path, default=Path(os.environ["LOCALAPPDATA"]) / "Programs/Sensory/bin")
    parser.add_argument("--snapshot", type=Path, help="Replay all four planes from a web snapshot.")
    args = parser.parse_args()
    grid = None
    if args.snapshot:
        try:
            data = args.snapshot.read_bytes()
            snapshot = json.loads(data)
            grid = snapshot["sensors"]["vision"]["grid"]
            if snapshot["schema"] != "amy-runtime-state-v1" or not isinstance(grid, list) or len(grid) != 256:
                raise ValueError("Expected an Amy snapshot with a 256-value vision grid.")
            if any(type(value) not in (int, float)
                   or not (-1 if index % 4 < 2 else 0) <= value <= 1
                   for index, value in enumerate(grid)):
                raise ValueError("Vision grid values must match the declared channel ranges.")
        except (OSError, ValueError, TypeError, KeyError) as error:
            parser.error(str(error))
    runner = (args.bin_dir / "cognia_system_run.exe").resolve(strict=True)
    run = ROOT / "snapshots/dpsh" / f"amy-spatial-{uuid4().hex}"
    run.mkdir(parents=True)

    def write(name, data):
        (run / name).write_bytes((json.dumps(data) + "\n").encode())

    def component(name, role):
        content = (run / name).read_bytes()
        return {"path": name, "role": role, "sha256": hashlib.sha256(content).hexdigest()}

    (run / "vision.cognia").write_bytes((ROOT / "cognia/amy_spatial.cognia").read_bytes())
    write("vision.json", {
        "schema": "cognia-dpsh-engine-v1", "network": "AmySpatial",
        "backend": "cpu", "seed": 42, "horizon_ns": HORIZON,
        "inputs": {"pixels": {"population": "Retina.cells", "delay_ns": 1, "gain": 1.0}},
        "outputs": {
            "field": {"population": "Field.cells", "readout": "membrane"},
            "quadrants": {"population": "Summary.cells", "readout": "membrane"},
        },
    })
    for mode in ("source", "sink"):
        write(f"{mode}.json", {"schema": "cognia-artifact-io-engine-v1", "mode": mode})
    engines = []
    for name in ("source", "vision", "sink"):
        components = [component(f"{name}.json", "configuration")]
        if name == "vision":
            components.append(component("vision.cognia", "declaration"))
        engines.append({"id": name, "config_hash": f"spatial-{name}-v1", "components": components})
    engines.append({"id": "summary", "config_hash": "spatial-summary-v1",
                    "components": [component("sink.json", "configuration")]})
    write("artifacts.json", {"schema": "cognia-system-artifacts-v2", "system": "AmySpatialReplay",
                            "system_graph_hash": GRAPH_HASH, "engines": engines})

    def replay(name, plane):
        write(f"{name}.jsonl", {"schema": "cognia-input-v1", "engine": "source", "time": 1, "values": plane})
        subprocess.run([
            str(runner), "--system", str(ROOT / "cognia/amy_spatial.system.cognia"),
            "--artifact-manifest", "artifacts.json", "--input-stream", f"{name}.jsonl",
            "--sample-at", f"vision@{SAMPLE_TIME}", "--until", str(HORIZON), "--output-dir", name,
        ], cwd=run, check=True, stdout=subprocess.DEVNULL)
        records = [json.loads(line) for line in (run / name / "output.jsonl").read_text().splitlines()]
        sampled = {row["engine"]: row["values"] for row in records if row["time"] == SAMPLE_TIME}
        if len(sampled.get("sink", [])) != 64 or len(sampled.get("summary", [])) != 4:
            raise RuntimeError(f"{name}: expected 64 field values and four quadrant values.")
        return sampled["sink"], sampled["summary"]

    if grid is not None:
        write("input-source.json", {"sha256": hashlib.sha256(data).hexdigest(), "planes": PLANES})
        for offset, name in enumerate(PLANES):
            output = replay(name, grid[offset::4])
            if len(output) != 64:
                raise RuntimeError(f"{name}: expected 64 membrane values.")
    else:
        for quadrant, (name, x) in enumerate((("left", 1), ("right", 6))):
            position = 3 * 8 + x
            plane = [0.0] * 64
            plane[position] = 1.0
            output, summary = replay(name, plane)
            if output[position] <= max(output[:position] + output[position + 1:]):
                raise RuntimeError(f"{name}: position {position} was not the strongest response: {output}")
            if summary[quadrant] <= max(summary[:quadrant] + summary[quadrant + 1:]):
                raise RuntimeError(f"{name}: quadrant {quadrant} was not the strongest response: {summary}")
            print(f"{name}: strongest response at cell {position}, quadrant {quadrant}")
    print(run)


if __name__ == "__main__":
    main()

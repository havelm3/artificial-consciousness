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
GRAPH_HASH = 15394403234040173241


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin-dir", type=Path, default=Path(os.environ["LOCALAPPDATA"]) / "Programs/Sensory/bin")
    parser.add_argument("--snapshot", type=Path, help="Replay the red–green plane of a web snapshot.")
    args = parser.parse_args()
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
        "outputs": {"field": {"population": "Field.cells", "readout": "membrane"}},
    })
    for mode in ("source", "sink"):
        write(f"{mode}.json", {"schema": "cognia-artifact-io-engine-v1", "mode": mode})
    engines = []
    for name in ("source", "vision", "sink"):
        components = [component(f"{name}.json", "configuration")]
        if name == "vision":
            components.append(component("vision.cognia", "declaration"))
        engines.append({"id": name, "config_hash": f"spatial-{name}-v1", "components": components})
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
        return next(row["values"] for row in records if row["time"] == SAMPLE_TIME)

    if args.snapshot:
        snapshot = json.loads(args.snapshot.read_bytes())
        grid = snapshot["sensors"]["vision"]["grid"]
        if snapshot["schema"] != "amy-runtime-state-v1" or len(grid) != 256:
            parser.error("Expected an Amy snapshot with a 256-value vision grid.")
        plane = grid[::4]
        if any(type(value) not in (int, float) or not -1 <= value <= 1 for value in plane):
            parser.error("Red–green plane values must be finite numbers in [-1, 1].")
        replay("snapshot", plane)
    else:
        for name, x in (("left", 1), ("right", 6)):
            position = 3 * 8 + x
            plane = [0.0] * 64
            plane[position] = 1.0
            output = replay(name, plane)
            if len(output) != 64 or output[position] <= max(output[:position] + output[position + 1:]):
                raise RuntimeError(f"{name}: position {position} was not the strongest response: {output}")
            print(f"{name}: strongest response at cell {position}")
    print(run)


if __name__ == "__main__":
    main()

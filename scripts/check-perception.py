"""Replay a synthetic sensory sample through the installed Cognia DPSH runner."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin-dir", type=Path, default=Path(os.environ["LOCALAPPDATA"]) / "Programs/Sensory/bin")
    args = parser.parse_args()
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
        "backend": "cpu", "seed": 42, "horizon_ns": 20000000,
        "inputs": {"sensory": ["colour_red_green", "colour_blue_yellow",
                               "luminance_motion", "audio_onset", "audio_bands"]},
        "outputs": {"salience": "Brain.amygdala"},
    })
    engines = []
    for engine, config in (("stimulus", "amy-source-v1"), ("brain", "amy-brain-v1"), ("result", "amy-sink-v1")):
        components = [component(f"{engine}.json", "configuration")]
        if engine == "brain":
            components.append(component("brain.cognia", "declaration"))
        engines.append({"id": engine, "config_hash": config, "components": components})
    write_json("artifacts.json", {"schema": "cognia-system-artifacts-v2", "system": "AmyPerception",
                                  "system_graph_hash": 7049958741222893048, "engines": engines})
    write_json("input.jsonl", {"schema": "cognia-input-v1", "engine": "stimulus",
                               "time": 1, "values": [0.7, -0.3, 0.6, 0.5, 0.2]})
    print(run, flush=True)
    return subprocess.run([
        str(runner), "--system", str(ROOT / "cognia/amy_perception.system.cognia"),
        "--artifact-manifest", "artifacts.json", "--input-stream", "input.jsonl",
        "--sample-at", "brain@10000000", "--until", "20000000", "--output-dir", "output",
    ], cwd=run).returncode


if __name__ == "__main__":
    raise SystemExit(main())

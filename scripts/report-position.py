"""Render a bounded Czech position report from a recorded native Cognia run."""
import argparse
import hashlib
import json
import math
from pathlib import Path

POSITIONS = ("vlevo nahoře", "vpravo nahoře", "vlevo dole", "vpravo dole")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("adapter", type=Path)
    parser.add_argument("result", type=Path, help="A case directory from check-spatial.py.")
    args = parser.parse_args()
    adapter = json.loads(args.adapter.read_bytes())
    case = args.result.resolve()
    manifest_hash = hashlib.sha256((case.parent / "artifacts.json").read_bytes()).hexdigest()
    if adapter.get("schema") != "amy-position-centroids-v1" or adapter.get("artifact_manifest_sha256") != manifest_hash:
        parser.error("Adapter does not match the Cognia artifact manifest.")
    representation = adapter["representation"]
    engine, width = {"dpsh-tiles": ("features", 32), "transformer-logits": ("transformed", 258)}[representation]
    vectors = [
        row["values"]
        for line in (case / "output.jsonl").read_bytes().splitlines()
        if (row := json.loads(line))["engine"] == engine and row["time"] == adapter["sample_time_ns"]
    ]
    centers = adapter["centroids"]
    if len(vectors) != 1 or len(centers) != 4 or any(
        len(vector) != width or not all(math.isfinite(value) for value in vector)
        for vector in [*vectors, *centers]
    ):
        parser.error("Missing or invalid Cognia output or centroids.")
    input_values = json.loads((case.parent / f"{case.name}.jsonl").read_bytes())["values"]
    distances = [math.dist(vectors[0], center) for center in centers]
    nearest = min(distances)
    limit = adapter.get("distance_limit", math.inf)
    if not any(input_values) or distances.count(nearest) != 1 or limit is None or nearest > limit:
        print("Poloha podnětu je nejistá.")
    else:
        print(f"Odhad polohy podnětu je {POSITIONS[distances.index(nearest)]}.")


if __name__ == "__main__":
    main()

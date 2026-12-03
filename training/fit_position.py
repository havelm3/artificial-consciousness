"""Fit and evaluate a nearest-centroid baseline for Amy position representations."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from statistics import mean
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    args = parser.parse_args()
    manifest_data = (args.dataset / "position-manifest.json").read_bytes()
    manifest = json.loads(manifest_data)
    representation = manifest.get("representation", "dpsh-tiles")
    width = {"dpsh-tiles": 32, "transformer-logits": 258}.get(representation)
    labels = range(4)
    if width is None or manifest.get("schema") != "amy-spatial-position-v1" or manifest.get("feature_width") != width:
        parser.error("Expected an Amy position dataset with a known representation.")

    splits = {}
    seen = set()
    for split in ("train", "validation", "test"):
        data = (args.dataset / f"position-{split}.jsonl").read_bytes()
        if hashlib.sha256(data).hexdigest() != manifest["sha256"][split]:
            parser.error(f"{split} hash mismatch.")
        rows = [json.loads(line) for line in data.splitlines()]
        for row in rows:
            position, label, vector = row["position"], row["quadrant"], row["features"]
            if type(position) is not int or not 0 <= position < 64 or position in seen:
                parser.error(f"Invalid or duplicate position in {split}.")
            if label != (position // 32) * 2 + (position % 8) // 4:
                parser.error(f"Incorrect quadrant label in {split}.")
            if len(vector) != width or not all(math.isfinite(value) for value in vector):
                parser.error(f"Invalid feature vector in {split}.")
            seen.add(position)
        if {row["quadrant"] for row in rows} != set(labels):
            parser.error(f"{split} must cover all four quadrants.")
        splits[split] = rows

    centroids = []
    for label in labels:
        vectors = [row["features"] for row in splits["train"] if row["quadrant"] == label]
        centroids.append([mean(column) for column in zip(*vectors)])

    metrics = {}
    for split in ("validation", "test"):
        predictions = []
        for row in splits[split]:
            distances = [math.dist(row["features"], center) for center in centroids]
            best = min(distances)
            predicted = distances.index(best) if distances.count(best) == 1 else None
            predictions.append({
                "id": row["id"], "actual": row["quadrant"], "predicted": predicted, "distance": best,
            })
        correct = sum(row["actual"] == row["predicted"] for row in predictions)
        metrics[split] = {"correct": correct, "count": len(predictions), "predictions": predictions}
        print(f"{split}: {correct}/{len(predictions)}")
    valid_distances = [row["distance"] for row in metrics["validation"]["predictions"]
                       if row["actual"] == row["predicted"]]
    distance_limit = max(valid_distances, default=None)
    test_rows = metrics["test"]["predictions"]
    accepted = [row for row in test_rows if row["predicted"] is not None
                and distance_limit is not None and row["distance"] <= distance_limit]
    metrics["test"]["calibrated"] = {
        "accepted": len(accepted),
        "correct": sum(row["actual"] == row["predicted"] for row in accepted),
        "abstained": len(test_rows) - len(accepted),
    }

    run = ROOT / "snapshots/adapter" / f"position-{uuid4().hex}"
    run.mkdir(parents=True)
    report = {"schema": "amy-position-centroids-v1", "representation": representation, "feature_width": width,
              "dataset_sha256": hashlib.sha256(manifest_data).hexdigest(),
              "artifact_manifest_sha256": manifest["artifact_manifest_sha256"],
              "sample_time_ns": manifest["sample_time_ns"],
              "distance_limit": distance_limit,
              "centroids": centroids, "metrics": metrics}
    path = run / "report.json"
    path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()

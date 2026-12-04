"""Read a verified split of the exported home position curriculum."""

import hashlib
import json


def load_position_split(root, split, difficulty=None, skill=None):
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    if manifest["schema_version"] != 1:
        raise ValueError("Unsupported position dataset schema version")
    rows = []
    for level in ("intro", "context", "multi-object"):
        if difficulty is not None and level != difficulty:
            continue
        relative = f"data/home-location/{level}/{split}.jsonl"
        file = manifest["files"].get(relative)
        if file is None:
            continue
        data = (root / relative).read_bytes()
        if hashlib.sha256(data).hexdigest() != file["sha256"]:
            raise ValueError(f"Dataset hash mismatch: {relative}")
        records = [json.loads(line) for line in data.decode("utf-8").splitlines()]
        if len(records) != file["rows"] or any(
            row["split"] != split or row["difficulty"] != level or row["domain"] != "home-location"
            for row in records
        ):
            raise ValueError(f"Invalid dataset partition: {relative}")
        rows.extend(row for row in records if skill is None or skill in row["skills"])
    if not rows:
        raise ValueError(f"No position scenes for split={split}, difficulty={difficulty}, skill={skill}")
    return [(row["scene"], row["question"], row["answer"]) for row in sorted(rows, key=lambda row: row["source_index"])]

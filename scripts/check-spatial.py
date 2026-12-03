"""Verify that the native DPSH readout preserves horizontal position."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import sys
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
SAMPLE_TIME = 10_000_000
HORIZON = 20_000_000
GRAPH_HASH = 15011981281948376587
HYBRID_GRAPH_HASH = 10097700708095869229
CZECH_GRAPH_HASH = 8543053504032075236
PLANES = (
    ("red", 0, 1),
    ("green", 0, -1),
    ("blue", 1, 1),
    ("yellow", 1, -1),
    ("luminance", 2, 1),
    ("motion", 3, 1),
)
QUADRANTS_CS = ("vlevo nahoře", "vpravo nahoře", "vlevo dole", "vpravo dole")
FEATURES_CS = {
    "red": "červená složka", "green": "zelená složka",
    "blue": "modrá složka", "yellow": "žlutá složka",
    "luminance": "jasová složka", "motion": "pohybová složka",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin-dir", type=Path, default=Path(os.environ["LOCALAPPDATA"]) / "Programs/Sensory/bin")
    parser.add_argument("--snapshot", type=Path, help="Replay camera features from a web snapshot.")
    native = parser.add_mutually_exclusive_group()
    native.add_argument("--reference-transformer", action="store_true")
    native.add_argument("--percept-checkpoint", type=Path, help="Native Czech model with a 32-value percept input.")
    parser.add_argument("--czech-checkpoint", type=Path, help="Compare with a text prompt built from DPSH.")
    parser.add_argument("--position-adapter", type=Path, help="Write a bounded red-channel report for a snapshot.")
    parser.add_argument("--export-position-data", action="store_true", help="Export labelled native DPSH features.")
    parser.add_argument("--test-intensity", type=float, default=1.0,
                        help="Dot intensity on the exported test split.")
    args = parser.parse_args()
    native_transformer = args.reference_transformer or args.percept_checkpoint is not None
    if args.position_adapter and (not args.snapshot or args.reference_transformer):
        parser.error("--position-adapter requires --snapshot and supports DPSH or the Czech percept checkpoint.")
    if args.export_position_data and (args.snapshot or args.reference_transformer or args.czech_checkpoint):
        parser.error("--export-position-data uses synthetic stimuli, optionally with --percept-checkpoint.")
    if not 0 < args.test_intensity <= 1 or (args.test_intensity != 1 and not args.export_position_data):
        parser.error("--test-intensity must be in (0, 1] and requires --export-position-data.")
    if args.czech_checkpoint:
        args.czech_checkpoint = args.czech_checkpoint.resolve(strict=True)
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
            if args.position_adapter:
                age = snapshot.get("sensor_age_ms", {}).get("vision", {}).get("grid")
                ttl = snapshot.get("sensor_ttl_ms")
                if type(age) is not int or type(ttl) is not int or not 0 <= age <= ttl:
                    raise ValueError("Position report requires a grid that was current when the snapshot was saved.")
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
    outputs = {
        "field": {"population": "Field.cells", "readout": "membrane"},
        "quadrants": {"population": "Summary.cells", "readout": "membrane"},
    }
    if not args.reference_transformer:
        outputs["features"] = {
            "population": ["InputTiles.cells", "RecurrentTiles.cells"], "readout": "membrane",
        }
    write("vision.json", {
        "schema": "cognia-dpsh-engine-v1", "network": "AmySpatial",
        "backend": "cpu", "seed": 42, "horizon_ns": HORIZON,
        "inputs": {"pixels": {"population": "Retina.cells", "delay_ns": 1, "gain": 1.0}},
        "outputs": outputs,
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
    system_name, declaration, graph_hash = "AmySpatialReplay", "amy_spatial.system.cognia", GRAPH_HASH
    if args.reference_transformer:
        system_name = "AmySpatialHybrid"
        declaration = "amy_spatial_hybrid.system.cognia"
        graph_hash = HYBRID_GRAPH_HASH
        reference = runner.parent.parent / "Cognia/examples/44-virtualized-percept-system/artifacts"
        components = []
        for suffix, role in (("cognia", "declaration"), ("ctm", "checkpoint"),
                             ("ctok", "tokenizer"), ("json", "configuration")):
            name = f"language.{suffix}"
            if role == "configuration":
                config = json.loads((reference / name).read_bytes())
                config["outputs"] = {"scores": "logits"}
                write(name, config)
            else:
                (run / name).write_bytes((reference / name).read_bytes())
            components.append(component(name, role))
        engines.extend([
            {"id": "language", "config_hash": "bounded-language-v1", "components": components},
            {"id": "transformed", "config_hash": "spatial-transform-result-v1",
             "components": [component("sink.json", "configuration")]},
        ])
    elif args.percept_checkpoint:
        system_name = "AmySpatialCzech"
        declaration = "amy_spatial_czech.system.cognia"
        graph_hash = CZECH_GRAPH_HASH
        (run / "language.cognia").write_bytes((ROOT / "cognia/amy_language_percept.cognia").read_bytes())
        (run / "language.ctm").write_bytes(args.percept_checkpoint.read_bytes())
        tokenizer = runner.parent.parent / "Cognia/examples/44-virtualized-percept-system/artifacts/language.ctok"
        (run / "language.ctok").write_bytes(tokenizer.read_bytes())
        write("language.json", {
            "schema": "cognia-transformer-engine-v1", "transformer": "AmyLanguage",
            "inputs": {"context": "percept_embedding"}, "outputs": {"scores": "logits"},
        })
        engines.extend([
            {"id": "language", "config_hash": "amy-language-percept-v1", "components": [
                component("language.cognia", "declaration"), component("language.ctm", "checkpoint"),
                component("language.ctok", "tokenizer"),
                component("language.json", "configuration"),
            ]},
            {"id": "transformed", "config_hash": "spatial-transform-result-v1",
             "components": [component("sink.json", "configuration")]},
        ])
    else:
        engines.append({"id": "features", "config_hash": "spatial-features-v1",
                        "components": [component("sink.json", "configuration")]})
    write("artifacts.json", {"schema": "cognia-system-artifacts-v2", "system": system_name,
                            "system_graph_hash": graph_hash, "engines": engines})

    def replay(name, plane):
        write(f"{name}.jsonl", {"schema": "cognia-input-v1", "engine": "source", "time": 1, "values": plane})
        subprocess.run([
            str(runner), "--system", str(ROOT / "cognia" / declaration),
            "--artifact-manifest", "artifacts.json", "--input-stream", f"{name}.jsonl",
            "--sample-at", f"vision@{SAMPLE_TIME}", "--until", str(HORIZON), "--output-dir", name,
        ], cwd=run, check=True, stdout=subprocess.DEVNULL)
        records = [json.loads(line) for line in (run / name / "output.jsonl").read_text().splitlines()]
        sampled = {row["engine"]: row["values"] for row in records if row["time"] == SAMPLE_TIME}
        if len(sampled.get("sink", [])) != 64 or len(sampled.get("summary", [])) != 4:
            raise RuntimeError(f"{name}: expected 64 field values and four quadrant values.")
        if not native_transformer:
            features = sampled.get("features", [])
            if len(features) != 32 or not all(math.isfinite(value) for value in features):
                raise RuntimeError(f"{name}: expected 32 finite spatial features.")
        if native_transformer:
            scores = sampled.get("transformed", [])
            if len(scores) != 258 or not all(math.isfinite(score) for score in scores):
                raise RuntimeError(f"{name}: expected 258 finite Transformer token scores.")
        return sampled

    def generate_report(name, summary, prompt):
        write(f"{name}-prompt.json", {"quadrants": summary, "prompt": prompt})
        command = [
            str(runner.with_name("cognia_transformer_run.exe")), prompt, "8",
            "--model", str(ROOT / "cognia/amy_language.cognia"),
            "--network", "AmyLanguage", "--artifact", str(args.czech_checkpoint),
        ]
        with (run / f"{name}-text.log").open("wb") as log:
            subprocess.run(command, cwd=run, check=True, stdout=log, stderr=subprocess.STDOUT)

    if args.export_position_data:
        feature_engine = "transformed" if args.percept_checkpoint else "features"
        representation = "transformer-logits" if args.percept_checkpoint else "dpsh-tiles"
        rows = {"train": [], "validation": [], "test": []}
        offsets = (("train", 1, 1), ("train", 2, 2), ("validation", 2, 1), ("test", 1, 2))
        for quadrant, label in enumerate(QUADRANTS_CS):
            for split, x, y in offsets:
                column = quadrant % 2 * 4 + x
                row = quadrant // 2 * 4 + y
                position = row * 8 + column
                name = f"position-{position}"
                plane = [0.0] * 64
                intensity = args.test_intensity if split == "test" else 1.0
                plane[position] = intensity
                sampled = replay(name, plane)
                rows[split].append({
                    "id": name, "position": position, "quadrant": quadrant,
                    "text": f"Červený bod je {label}.", "features": sampled[feature_engine],
                    "intensity": intensity,
                })
        hashes = {}
        for split, records in rows.items():
            path = run / f"position-{split}.jsonl"
            with path.open("w", encoding="utf-8", newline="\n") as stream:
                for record in records:
                    stream.write(json.dumps(record, ensure_ascii=False) + "\n")
            hashes[split] = hashlib.sha256(path.read_bytes()).hexdigest()
        write("position-manifest.json", {
            "schema": "amy-spatial-position-v1", "source": "synthetic-red-dot",
            "feature_width": 258 if args.percept_checkpoint else 32,
            "representation": representation, "sample_time_ns": SAMPLE_TIME, "seed": 42,
            "test_intensity": args.test_intensity,
            "artifact_manifest_sha256": hashlib.sha256((run / "artifacts.json").read_bytes()).hexdigest(),
            "counts": {split: len(records) for split, records in rows.items()}, "sha256": hashes,
        })
    elif grid is not None:
        write("input-source.json", {"sha256": hashlib.sha256(data).hexdigest(), "planes": PLANES})
        for name, offset, sign in PLANES:
            plane = [max(0.0, sign * value) for value in grid[offset::4]]
            sampled = replay(name, plane)
            if name == "red" and args.position_adapter:
                report = subprocess.run([
                    sys.executable, "-X", "utf8", str(ROOT / "scripts/report-position.py"),
                    str(args.position_adapter), str(run / name),
                ], check=True, stdout=subprocess.PIPE)
                (run / "position-report.txt").write_bytes(report.stdout)
            if args.czech_checkpoint:
                summary = sampled["summary"]
                strongest = max(summary)
                prompt = "Poloha podnětu je nejistá."
                if max(plane) > 0 and strongest > 0 and summary.count(strongest) == 1:
                    position = QUADRANTS_CS[summary.index(strongest)]
                    prompt = f"Nejvyšší odezva pro kanál {FEATURES_CS[name]} je {position}."
                generate_report(name, summary, prompt)
    else:
        token_scores = []
        for quadrant, (name, x) in enumerate((("left", 1), ("right", 6))):
            position = 3 * 8 + x
            plane = [0.0] * 64
            plane[position] = 1.0
            sampled = replay(name, plane)
            output, summary = sampled["sink"], sampled["summary"]
            if native_transformer:
                token_scores.append(sampled["transformed"])
            if output[position] <= max(output[:position] + output[position + 1:]):
                raise RuntimeError(f"{name}: position {position} was not the strongest response: {output}")
            if summary[quadrant] <= max(summary[:quadrant] + summary[quadrant + 1:]):
                raise RuntimeError(f"{name}: quadrant {quadrant} was not the strongest response: {summary}")
            print(f"{name}: strongest response at cell {position}, quadrant {quadrant}")
            if args.czech_checkpoint:
                strongest = max(range(len(summary)), key=summary.__getitem__)
                prompt = f"Červený bod je {QUADRANTS_CS[strongest]}."
                generate_report(name, summary, prompt)
        if native_transformer:
            distinct = token_scores[0] != token_scores[1]
            if args.percept_checkpoint and not distinct:
                raise RuntimeError("The Czech Transformer produced identical scores for both positions.")
            print(f"Transformer token scores differ: {distinct}")
    print(run)


if __name__ == "__main__":
    main()

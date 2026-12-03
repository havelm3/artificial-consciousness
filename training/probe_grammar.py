"""Compare Czech agreement pairs using frozen Cognia checkpoint loss."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
PAIRS = (
    ("Sešit je žlutý.", "Sešit je žlutá."),
    ("Tužka je žlutá.", "Tužka je žlutý."),
    ("Pravítko je žluté.", "Pravítko je žlutý."),
)
CHILD_PAIRS = (
    ("Ponožka je čistá.", "Ponožka je čisté."),
    ("Meloun je velký.", "Meloun je velká."),
    ("Koště je dlouhé.", "Koště je dlouhá."),
    ("Houba je mokrá.", "Houba je mokré."),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("--bin-dir", type=Path, default=Path(os.environ["LOCALAPPDATA"]) / "Programs/Sensory/bin")
    parser.add_argument("--compare-random", action="store_true")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--suite", choices=["original", "child"], default="original")
    args = parser.parse_args()
    pairs = CHILD_PAIRS if args.suite == "child" else PAIRS
    checkpoint = args.checkpoint.resolve(strict=True)
    runner = (args.bin_dir / "cognia_transformer_train.exe").resolve(strict=True)
    run = ROOT / "snapshots/transformer" / f"grammar-{uuid4().hex}"
    run.mkdir(parents=True)

    def score(name, text, initial):
        data = (text + "\n").encode("utf-8")
        corpus = run / f"{name}.txt"
        corpus.write_bytes(data)
        command = [
            str(runner), "--model", str(ROOT / "cognia/amy_language.cognia"),
            "--network", "AmyLanguage", "--seed", str(args.seed),
            "--corpus", str(corpus), "--validation", str(corpus), "--output", "unused.ctm",
            "--sequence-length", str(len(data) - 1), "--eval-windows", "1",
            "--dry-run",
        ]
        if initial:
            command.extend(["--init", str(initial)])
        result = subprocess.run(command, cwd=run, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True, encoding="utf-8")
        (run / f"{name}.log").write_text(result.stdout, encoding="utf-8")
        result.check_returncode()
        if not re.search(r"\bsteps=0\b", result.stdout):
            raise RuntimeError(f"Expected frozen evaluation. See {name}.log.")
        loss = re.search(r"\bval_loss_after=([\d.eE+-]+)", result.stdout)
        if loss is None:
            raise RuntimeError(f"No evaluation score. See {name}.log.")
        return float(loss.group(1))

    def probe(label, initial):
        rows = []
        for index, (correct, incorrect) in enumerate(pairs):
            if len(correct.encode("utf-8")) != len(incorrect.encode("utf-8")):
                raise ValueError("Both alternatives must have the same byte length.")
            correct_loss = score(f"{label}-{index}-correct", correct, initial)
            incorrect_loss = score(f"{label}-{index}-incorrect", incorrect, initial)
            preference = ("correct" if correct_loss < incorrect_loss else
                          "incorrect" if incorrect_loss < correct_loss else "tie")
            rows.append({"correct": correct, "incorrect": incorrect, "correct_loss": correct_loss,
                         "incorrect_loss": incorrect_loss, "preference": preference})
        print(f"{label}: {sum(row['preference'] == 'correct' for row in rows)}/{len(rows)}")
        return rows

    report = {"checkpoint_sha256": hashlib.sha256(checkpoint.read_bytes()).hexdigest(),
              "seed": args.seed, "suite": args.suite, "pairs": probe("checkpoint", checkpoint)}
    if args.compare_random:
        report["random_baseline"] = probe("random", None)
    (run / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(run / "report.json")


if __name__ == "__main__":
    main()

"""Compare frozen byte-model scores at the answer boundary with generation."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
from uuid import uuid4

from home_position import CAPACITY_CASES, position_prompt

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("--bin-dir", type=Path, default=Path(os.environ["LOCALAPPDATA"]) / "Programs/Sensory/bin")
    args = parser.parse_args()
    checkpoint = args.checkpoint.resolve(strict=True)
    model = ROOT / "cognia/amy_language.cognia"
    trainer = (args.bin_dir / "cognia_transformer_train.exe").resolve(strict=True)
    runner = trainer.with_name("cognia_transformer_run.exe")
    scene, question, answer = CAPACITY_CASES[0]
    prompt = position_prompt(scene, question) + " "
    run = ROOT / "snapshots/transformer" / f"position-boundary-{uuid4().hex}"
    run.mkdir(parents=True)

    flags = ["--model", str(model), "--network", "AmyLanguage"]
    generated = subprocess.check_output(
        [str(runner), prompt, "1", *flags, "--artifact", str(checkpoint)]
    ).decode("utf-8", errors="replace").splitlines()[0]

    candidates = sorted({answer[0], "h", "s", "e"} | ({generated} if len(generated) == 1 and generated.isascii() else set()))
    scores = {}
    for index, candidate in enumerate(candidates):
        data = (prompt + candidate).encode("utf-8")
        corpus = run / f"candidate-{index}.txt"
        corpus.write_bytes(data)
        result = subprocess.run([
            str(trainer), *flags, "--init", str(checkpoint), "--corpus", str(corpus),
            "--validation", str(corpus), "--output", "unused.ctm", "--dry-run",
            "--sequence-length", str(len(data) - 1), "--eval-windows", "1",
        ], cwd=run, check=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        (run / f"candidate-{index}.log").write_text(result.stdout, encoding="utf-8")
        match = re.search(r"\bval_loss_after=([\d.eE+-]+)", result.stdout)
        if match is None or f"validation_tokens={len(data)} " not in result.stdout:
            raise RuntimeError("Trainer did not score the expected full byte sequence.")
        scores[candidate] = float(match.group(1))
    report = {"expected": answer[0], "generated": generated, "prefix": prompt,
              "prefix_plus_candidate_mean_nll": scores}
    path = run / "report.json"
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=True))
    print(path)


if __name__ == "__main__":
    main()

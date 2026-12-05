"""Diagnose whether a frozen checkpoint prefers the location stated in a scene."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
from uuid import uuid4

from home_position import (
    CUP_QUESTION, POSITION_BPE_MODELS, POSITION_CASES, POSITION_MOVED_OBJECT_CONTRAST_VALIDATION,
    position_chat_record, position_prompt,
)

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("--bin-dir", type=Path, default=Path(os.environ["LOCALAPPDATA"]) / "Programs/Sensory/bin")
    parser.add_argument("--subtract-question-only", action="store_true")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--cup", action="store_true")
    group.add_argument("--when", action="store_true", help="Rank the times in each held-out scene.")
    group.add_argument("--what", action="store_true", help="Rank the objects in held-out contrast pairs.")
    parser.add_argument("--compact-chat", action="store_true")
    parser.add_argument("--question-first", action="store_true")
    parser.add_argument("--position-tokenizer", type=Path)
    parser.add_argument("--position-width", type=int, choices=POSITION_BPE_MODELS, default=32)
    args = parser.parse_args()
    checkpoint = args.checkpoint.resolve(strict=True)
    runner = (args.bin_dir / "cognia_transformer_train.exe").resolve(strict=True)
    tokenizer = args.position_tokenizer.resolve(strict=True) if args.position_tokenizer else None
    if args.position_width != 32 and not tokenizer:
        parser.error("--position-width above 32 requires --position-tokenizer")
    if tokenizer:
        model_name = POSITION_BPE_MODELS[args.position_width]
    else:
        model_name = "amy_language.cognia"
    model = ROOT / "cognia" / model_name
    run = ROOT / "snapshots/transformer" / f"position-choices-{uuid4().hex}"
    run.mkdir(parents=True)

    def score(index, text):
        # The CLI requires a corpus longer than the window. One evaluation
        # window selects only the first dialogue, so copies only satisfy loading.
        data = (text * 8).encode("utf-8")
        corpus = run / f"{index}.txt"
        corpus.write_bytes(data)
        command = [
            str(runner), "--model", str(model), "--network", "AmyLanguage",
            "--init", str(checkpoint), "--corpus", str(corpus), "--validation", str(corpus),
            "--output", "unused.ctm", "--sequence-length", "128",
            "--eval-windows", "1", "--assistant-only", "--dry-run",
        ]
        if tokenizer:
            command.extend(["--tokenizer", str(tokenizer)])
        result = subprocess.run(command, cwd=run, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                text=True, encoding="utf-8")
        (run / f"{index}.log").write_text(result.stdout, encoding="utf-8")
        result.check_returncode()
        loss = re.search(r"\bval_loss_after=([\d.eE+-]+)", result.stdout)
        if loss is None or not re.search(r"\bsteps=0\b", result.stdout):
            raise RuntimeError(f"No frozen answer score. See {index}.log.")
        return float(loss.group(1))

    cases = [case for case in POSITION_CASES["validation"] if not args.cup or case[1] == CUP_QUESTION]
    if args.when:
        cases = [case for case in cases if case[1].startswith("Kdy ")]
    if args.what:
        cases = [cases[i] for i in POSITION_MOVED_OBJECT_CONTRAST_VALIDATION]
    rows = []
    question_only = {}
    for index, (scene, question, expected) in enumerate(cases):
        if args.when:
            choices = sorted({answer for observation, _, answer in cases if observation == scene})
            if len(choices) != 2:
                raise ValueError(f"Expected two time options for {scene!r}")
        elif args.what:
            _, other_question, other_answer = cases[index ^ 1]
            if other_question != question or other_answer == expected:
                raise ValueError(f"Invalid moved-object contrast pair at scene {index}")
            choices = sorted((expected, other_answer))
        else:
            choices = sorted({answer for _, query, answer in cases if query == question} | {"Nevím."})
        prompt = position_prompt(scene, question, args.question_first)
        losses = {
            answer: score(f"{index}-{choice}", position_chat_record(prompt, answer, args.compact_chat))
            for choice, answer in enumerate(choices)
        }
        ranking = losses
        if args.subtract_question_only:
            key = (question, tuple(choices)) if args.when or args.what else question
            if key not in question_only:
                question_only[key] = {
                    answer: score(f"question-{index}-{choice}", position_chat_record(question, answer, args.compact_chat))
                    for choice, answer in enumerate(choices)
                }
            ranking = {answer: loss - question_only[key][answer] for answer, loss in losses.items()}
        best = min(ranking.values())
        winners = [answer for answer, loss in ranking.items() if loss == best]
        predicted = winners[0] if len(winners) == 1 else None
        rows.append({"scene": scene, "question": question, "expected": expected,
                     "predicted": predicted, "answer_losses": losses, "ranking_scores": ranking})
    correct = sum(row["expected"] == row["predicted"] for row in rows)
    report = {"schema": "amy-position-choice-probe-v1", "split": "validation",
              "cup": args.cup, "compact_chat": args.compact_chat, "question_first": args.question_first,
              "tokenizer_sha256": hashlib.sha256(tokenizer.read_bytes()).hexdigest() if tokenizer else None,
              "subtract_question_only": args.subtract_question_only,
              "question_only_losses": {str(key): losses for key, losses in question_only.items()},
              "checkpoint_sha256": hashlib.sha256(checkpoint.read_bytes()).hexdigest(),
              "correct": correct, "cases": rows}
    if args.when:
        report["when"] = True
    if args.what:
        report["what"] = True
    path = run / "report.json"
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Expected answer ranked first: {correct}/{len(rows)}")
    print(path)


if __name__ == "__main__":
    main()

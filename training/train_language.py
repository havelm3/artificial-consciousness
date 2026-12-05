"""Run the installed Cognia CPU trainer on the Czech curriculum."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
from uuid import uuid4

from home_position import (
    CAPACITY_CASES, CUP_QUESTION, POSITION_BPE_MODELS, POSITION_CASES, position_chat_record, position_prompt,
)
from position_dataset import load_position_split

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", type=int, choices=range(6), default=0)
    parser.add_argument("--lesson", choices=("kuchyne", "koupelna", "pokoj", "obyvak", "poloha-doma"))
    parser.add_argument("--assistant-only", action="store_true", help="Train only on answer spans for poloha-doma.")
    parser.add_argument("--compact-chat", action="store_true", help="Use compact chat-v2 boundaries for position answers.")
    parser.add_argument("--question-first", action="store_true")
    parser.add_argument("--position-bpe", action="store_true", help="Train a 320-token BPE tokenizer from this run's training corpus.")
    parser.add_argument("--position-tokenizer", type=Path, help="Reuse a 320-token position tokenizer artifact.")
    parser.add_argument("--position-width", type=int, choices=POSITION_BPE_MODELS, default=32)
    parser.add_argument("--position-data", type=Path, help="Read the exported JSONL curriculum.")
    parser.add_argument("--position-difficulty", choices=("intro", "context", "multi-object"))
    parser.add_argument("--position-skill", choices=("locate_from_context", "answer_unknown",
                                                     "instruction_vs_outcome", "track_multiple_objects",
                                                     "contrast_locations", "starter_cup", "infer_cup_location",
                                                     "bathroom_towel"))
    parser.add_argument("--capacity-probe", action="store_true", help="Fit known examples and score those same examples.")
    parser.add_argument("--known-count", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--position-phase", choices=("all", "stated", "cup"), default="all",
                        help="Start with training scenes that specify a contrasting location.")
    parser.add_argument("--steps", type=int, default=20)
    parser.add_argument("--eval-windows", type=int, help="Number of validation windows Cognia evaluates.")
    parser.add_argument("--cuda", action="store_true", help="Use the Cognia CUDA trainer.")
    parser.add_argument("--learning-rate", type=float, default=5e-5)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--sequence-length", type=int, choices=range(2, 257), metavar="2..256")
    parser.add_argument("--init", type=Path)
    parser.add_argument("--evaluate", action="store_true", help="Score --init against the test split without training.")
    parser.add_argument("--random-baseline", action="store_true", help="Score an untrained model on the test split.")
    parser.add_argument("--percept-model", action="store_true", help="Use the declaration with an embedding input.")
    parser.add_argument("--bin-dir", type=Path, default=Path(os.environ["LOCALAPPDATA"]) / "Programs/Sensory/bin")
    args = parser.parse_args()
    if args.eval_windows is not None and args.eval_windows < 1:
        parser.error("--eval-windows must be positive")
    bpe = args.position_bpe or args.position_tokenizer is not None
    if args.position_width != 32 and not bpe:
        parser.error("--position-width above 32 requires a position tokenizer")
    if args.sequence_length and args.sequence_length > 128 and args.position_width != 128:
        parser.error("--sequence-length above 128 requires --position-width 128")
    if args.capacity_probe and (args.lesson != "poloha-doma" or args.stage != 5
                                or args.position_bpe or args.percept_model or args.assistant_only or args.init
                                or args.evaluate or args.random_baseline):
        parser.error("--capacity-probe requires a fresh plain-text model for --lesson poloha-doma --stage 5")
    if args.known_count != 3 and not args.capacity_probe:
        parser.error("--known-count requires --capacity-probe")
    if bpe and (args.lesson != "poloha-doma" or args.stage != 5 or args.percept_model):
        parser.error("The position tokenizer requires --lesson poloha-doma --stage 5 and a text model.")
    if args.position_bpe and (args.init or args.position_tokenizer or args.evaluate or args.random_baseline):
        parser.error("--position-bpe starts a fresh model; reuse its tokenizer with --position-tokenizer.")
    if args.assistant_only and (args.lesson != "poloha-doma" or args.stage != 5):
        parser.error("--assistant-only requires --lesson poloha-doma --stage 5")
    if args.compact_chat and not args.assistant_only:
        parser.error("--compact-chat requires --assistant-only")
    if args.question_first and not args.assistant_only:
        parser.error("--question-first requires --assistant-only")
    if args.position_phase == "stated" and (not args.assistant_only or args.evaluate or args.random_baseline):
        parser.error("--position-phase stated requires answer-only training.")
    if args.position_phase == "cup" and (args.lesson != "poloha-doma" or args.stage != 5
                                         or args.evaluate or args.random_baseline or args.capacity_probe):
        parser.error("--position-phase cup requires home position training.")
    if args.steps < 1:
        parser.error("--steps must be positive")
    if not math.isfinite(args.learning_rate) or args.learning_rate <= 0:
        parser.error("--learning-rate must be finite and positive")
    if args.random_baseline and (args.init is not None or args.evaluate):
        parser.error("--random-baseline excludes --init and --evaluate")
    if args.evaluate and args.init is None:
        parser.error("--evaluate requires --init")
    evaluate_only = args.evaluate or args.random_baseline
    if (args.position_difficulty or args.position_skill) and not args.position_data:
        parser.error("Position filters require --position-data.")
    if args.position_data and (not args.assistant_only or args.position_phase != "all"):
        parser.error("--position-data requires --assistant-only and --position-phase all.")
    if evaluate_only and (args.position_difficulty or args.position_skill):
        parser.error("Position filters apply only during training.")
    evaluation_split = "known" if args.capacity_probe else "test" if evaluate_only else "validation"
    position_cases = POSITION_CASES
    if args.position_data:
        try:
            position_cases = {
                split: load_position_split(args.position_data, split,
                                           args.position_difficulty if split == "train" else None,
                                           args.position_skill if split == "train" else None)
                for split in ("train", evaluation_split)
            }
        except (OSError, ValueError, KeyError) as error:
            parser.error(str(error))
    sequence_length = args.sequence_length or (8, 24, 32, 48, 64, 64)[args.stage]
    trainer_name = "cognia_transformer_train_cuda.exe" if args.cuda else "cognia_transformer_train.exe"
    trainer = (args.bin_dir / trainer_name).resolve(strict=True)
    model_name = "amy_language_percept.cognia" if args.percept_model else "amy_language.cognia"
    if bpe:
        model_name = POSITION_BPE_MODELS[args.position_width]
    model = ROOT / "cognia" / model_name
    initial = args.init.resolve(strict=True) if args.init else None
    run = ROOT / "snapshots/transformer" / uuid4().hex
    run.mkdir(parents=True)

    def digest(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    for split in ("train", evaluation_split):
        if args.capacity_probe:
            rows = [
                {"text": f"{position_prompt(scene, question)} {answer}", "stage": 5, "lesson": "poloha-doma"}
                for scene, question, answer in CAPACITY_CASES[:args.known_count]
            ]
        else:
            source = ROOT / f"training/data/curriculum-{split}.jsonl"
            rows = [json.loads(line) for line in source.read_text(encoding="utf-8").splitlines()]
        corpus = "\n".join(
            row["text"] for row in rows
            if row["stage"] <= args.stage and (args.lesson is None or row.get("lesson") == args.lesson)
        ) + "\n"
        if args.assistant_only:
            corpus = "".join(
                position_chat_record(position_prompt(scene, question, args.question_first), answer, args.compact_chat)
                for scene, question, answer in position_cases[split]
                if split != "train" or args.position_phase == "all" or answer != "Nevím."
            )
        if args.position_phase == "cup":
            records = [
                (position_prompt(scene, question, args.question_first), answer)
                for scene, question, answer in POSITION_CASES[split] if question == CUP_QUESTION
            ]
            if args.assistant_only:
                corpus = "".join(position_chat_record(prompt, answer, args.compact_chat)
                                 for prompt, answer in records)
            else:
                corpus = "".join(f"{prompt} {answer}\n" for prompt, answer in records)
        encoded = corpus.encode("utf-8")
        if len(encoded) <= sequence_length:
            parser.error(f"stage {args.stage}: {split} corpus must exceed the {sequence_length}-byte window")
        (run / f"{split}.txt").write_bytes(encoded)

    tokenizer = args.position_tokenizer.resolve(strict=True) if args.position_tokenizer else None
    if args.position_bpe:
        tokenizer = run / "position.ctok"
        subprocess.run([str(trainer.with_name("cognia_transformer_tokenizer.exe")),
                        str(run / "train.txt"), str(tokenizer), "320"], check=True, stdout=subprocess.DEVNULL)

    command = [str(trainer), "--model", str(model), "--network", "AmyLanguage",
               "--corpus", "train.txt", "--validation", f"{evaluation_split}.txt",
               "--output", "language.ctm", "--steps", str(args.steps),
               "--learning-rate", str(args.learning_rate),
               "--sequence-length", str(sequence_length), "--batch-size", "2", "--seed", str(args.seed)]
    if initial:
        command.extend(["--init", str(initial)])
    if tokenizer:
        command.extend(["--tokenizer", str(tokenizer)])
    if args.assistant_only:
        command.append("--assistant-only")
    if args.eval_windows is not None:
        command.extend(["--eval-windows", str(args.eval_windows)])
    if evaluate_only:
        command.append("--dry-run")
    mode = ("capacity-probe" if args.capacity_probe else "random-baseline" if args.random_baseline
            else "evaluate" if args.evaluate else "train")
    manifest = {"stage": args.stage, "lesson": args.lesson, "position_phase": args.position_phase,
                "position_data": str(args.position_data.resolve()) if args.position_data else None,
                "position_difficulty": args.position_difficulty, "position_skill": args.position_skill,
                "compact_chat": args.compact_chat,
                "question_first": args.question_first,
                "evaluation_split": evaluation_split,
                "mode": mode, "command": command, "sha256": {
        "trainer": digest(trainer), "model": digest(model),
        "launcher": digest(Path(__file__)),
        "train": digest(run / "train.txt"), evaluation_split: digest(run / f"{evaluation_split}.txt"),
        "init": digest(initial) if initial else None,
        "tokenizer": digest(tokenizer) if tokenizer else None,
    }}
    (run / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(run, flush=True)
    with (run / "training.log").open("wb") as log:
        result = subprocess.run(command, cwd=run, stdout=log, stderr=subprocess.STDOUT)
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())

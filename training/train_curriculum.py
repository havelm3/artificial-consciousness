"""Train successive Czech lessons and initialize each from the previous checkpoint."""
import argparse
from pathlib import Path
import subprocess
import sys

TRAINER = Path(__file__).with_name("train_language.py")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through-stage", type=int, choices=range(6), default=2)
    parser.add_argument("--steps-per-stage", type=int, default=20)
    parser.add_argument("--learning-rate", type=float, default=5e-5)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--bin-dir", type=Path)
    parser.add_argument("--percept-model", action="store_true")
    args = parser.parse_args()
    if args.steps_per_stage < 1:
        parser.error("--steps-per-stage must be positive")

    checkpoint = None
    for stage in range(args.through_stage + 1):
        command = [
            sys.executable, str(TRAINER), "--stage", str(stage),
            "--steps", str(args.steps_per_stage), "--seed", str(args.seed),
            "--learning-rate", str(args.learning_rate),
        ]
        if args.bin_dir:
            command.extend(["--bin-dir", str(args.bin_dir)])
        if args.percept_model:
            command.append("--percept-model")
        if checkpoint:
            command.extend(["--init", str(checkpoint)])
        result = subprocess.run(command, stdout=subprocess.PIPE, text=True)
        run_path = result.stdout.strip()
        if result.returncode:
            if run_path:
                print(f"Stage {stage} failed. Log: {Path(run_path) / 'training.log'}", file=sys.stderr)
            raise SystemExit(result.returncode)
        run = Path(run_path)
        checkpoint = run / "language.ctm"
        if not checkpoint.is_file():
            parser.exit(1, f"Stage {stage} did not promote a checkpoint. Results: {run}\n")
        print(f"Stage {stage}: {checkpoint}", flush=True)


if __name__ == "__main__":
    main()

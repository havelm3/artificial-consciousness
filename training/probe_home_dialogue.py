"""Check reproducible Czech generation on short, context-grounded home questions."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
CASES = (
    ("kuchyne", "Piju kakao. Co piješ?", "kakao"),
    ("kuchyne", "Jím sýr. Co jíš?", "sýr"),
    ("koupelna", "Jsem ve sprše. Kde jsi?", "sprše"),
    ("koupelna", "Držím žínku. Co držíš?", "žínku"),
    ("pokoj", "Držím plyšáka. Co držíš?", "plyšáka"),
    ("pokoj", "Zvoní budík. Co zvoní?", "budík"),
    ("obyvak", "Vypínám televizi. Co vypínáš?", "televizi"),
    ("obyvak", "Váza je na stole. Kde je váza?", "na stole"),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("--bin-dir", type=Path, default=Path(os.environ["LOCALAPPDATA"]) / "Programs/Sensory/bin")
    args = parser.parse_args()
    checkpoint = args.checkpoint.resolve(strict=True)
    runner = (args.bin_dir / "cognia_transformer_run.exe").resolve(strict=True)
    model = ROOT / "cognia/amy_language.cognia"
    rows = []
    for theme, question, target in CASES:
        result = subprocess.run([
            str(runner), question + " ", "32", "--model", str(model),
            "--network", "AmyLanguage", "--artifact", str(checkpoint),
        ], check=True, stdout=subprocess.PIPE)
        lines = result.stdout.decode("utf-8", errors="replace").splitlines()
        if not lines or not lines[-1].startswith("stop="):
            raise RuntimeError("Unexpected output from Cognia generation.")
        completion = "\n".join(lines[:-1]).strip()
        matched = bool(re.search(rf"\b{re.escape(target)}\b", completion.casefold()))
        rows.append({"lesson": theme, "prompt": question, "target": target,
                     "completion": completion, "target_present": matched})
    run = ROOT / "snapshots/transformer" / f"home-dialogue-{uuid4().hex}"
    run.mkdir(parents=True)
    matches = sum(row["target_present"] for row in rows)
    report = {
        "schema": "amy-home-dialogue-probe-v1",
        "checkpoint_sha256": hashlib.sha256(checkpoint.read_bytes()).hexdigest(),
        "max_new_tokens": 32, "target_matches": matches, "cases": rows,
    }
    path = run / "report.json"
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Expected phrase present: {matches}/{len(rows)}")
    print(path)


if __name__ == "__main__":
    main()

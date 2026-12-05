"""Check reproducible Czech generation on short, context-grounded home questions."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import subprocess
import time
import urllib.error
import urllib.request
from contextlib import contextmanager, nullcontext
from uuid import uuid4

from czech_words import word_forms

from home_position import (
    CAPACITY_CASES, CUP_QUESTION, POSITION_BPE_MODELS, POSITION_CASES, POSITION_CONTRAST_RANGES,
    POSITION_GATE_CASES, POSITION_PARAPHRASES, POSITION_JUSTIFICATION_RANGES,
    position_chat_prompt, position_prompt,
)
from position_dataset import load_position_split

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


@contextmanager
def utf8_server(runner, model, checkpoint, tokenizer):
    with socket.socket() as reservation:
        reservation.bind(("127.0.0.1", 0))
        port = reservation.getsockname()[1]
    url = f"http://127.0.0.1:{port}"
    server_name = runner.name.replace("_run", "_serve")
    command = [str(runner.with_name(server_name)), str(model), str(checkpoint),
               "--network", "AmyLanguage", "--host", "127.0.0.1", "--port", str(port)]
    if tokenizer:
        command.extend(["--tokenizer", str(tokenizer)])
    flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
    with subprocess.Popen(command, stdout=subprocess.DEVNULL, creationflags=flags) as server:
        try:
            for _ in range(50):
                if server.poll() is not None:
                    raise RuntimeError(f"Cognia server exited with status {server.returncode}.")
                try:
                    with urllib.request.urlopen(url + "/_health", timeout=1):
                        break
                except OSError:
                    time.sleep(0.1)
            else:
                raise RuntimeError("Cognia server did not become ready.")
            yield url
        finally:
            if server.poll() is None:
                server.terminate()


def generate(prompt, runner, model, checkpoint, tokenizer, url, max_new_tokens=32):
    utf8_fallback = False
    if url:
        for limit in range(max_new_tokens, max_new_tokens - 4, -1):
            data = json.dumps({"prompt": prompt, "max_new_tokens": limit, "mode": "greedy"}).encode("utf-8")
            request = urllib.request.Request(url + "/generate", data=data,
                                             headers={"Content-Type": "application/json"})
            try:
                with urllib.request.urlopen(request, timeout=15) as response:
                    result = json.load(response)
            except urllib.error.HTTPError as error:
                if error.code == 409:
                    return "", "context_overflow"
                if error.code == 400:
                    details = error.read()
                    incomplete = b"incomplete UTF-8 string" in details
                    if incomplete and limit > max_new_tokens - 3:
                        # Stop before the partial character to preserve the greedy prefix.
                        continue
                    if incomplete or b"invalid UTF-8 byte" in details:
                        utf8_fallback = True
                        break
                raise
            status = result["stop_reason"] if limit == max_new_tokens else f"utf8_retry_{limit}"
            return result["text"].strip(), status
    command = [str(runner), prompt, str(max_new_tokens), "--model", str(model),
               "--network", "AmyLanguage", "--artifact", str(checkpoint)]
    if tokenizer:
        command.extend(["--tokenizer", str(tokenizer)])
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode and b"exceeds model context" in result.stderr:
        return "", "context_overflow"
    if result.returncode and result.stderr:
        raise RuntimeError(result.stderr.decode("utf-8", errors="replace").strip())
    result.check_returncode()
    lines = result.stdout.decode("utf-8", errors="replace").splitlines()
    if not lines or not lines[-1].startswith("stop="):
        raise RuntimeError("Unexpected output from Cognia generation.")
    return "\n".join(lines[:-1]).strip(), "utf8_cli_fallback" if utf8_fallback else lines[-1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("--bin-dir", type=Path, default=Path(os.environ["LOCALAPPDATA"]) / "Programs/Sensory/bin")
    parser.add_argument("--suite", choices=("home", "position"), default="home")
    parser.add_argument("--chat-format", action="store_true")
    parser.add_argument("--compact-chat", action="store_true")
    parser.add_argument("--question-first", action="store_true")
    parser.add_argument("--split", choices=("train", "validation", "test", "known", "paraphrase",
                                            "cup-train", "cup-validation", "multi-object-train",
                                            "starter-cup-train", "starter-cup-validation"),
                        default="test")
    parser.add_argument("--position-tokenizer", type=Path)
    parser.add_argument("--position-width", type=int, choices=POSITION_BPE_MODELS, default=32)
    parser.add_argument("--known-count", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--transport", choices=("http", "cli"), default="http")
    parser.add_argument("--cuda", action="store_true", help="Use the Cognia CUDA generator.")
    args = parser.parse_args()
    if args.compact_chat and not args.chat_format:
        parser.error("--compact-chat requires --chat-format")
    if args.question_first and (args.suite != "position" or not args.chat_format):
        parser.error("--question-first requires --suite position --chat-format")
    if args.known_count != 3 and args.split != "known":
        parser.error("--known-count requires --split known")
    if args.suite == "home" and args.split != "test":
        parser.error("Only --suite position supports custom splits.")
    checkpoint = args.checkpoint.resolve(strict=True)
    runner_name = "cognia_transformer_run_cuda.exe" if args.cuda else "cognia_transformer_run.exe"
    runner = (args.bin_dir / runner_name).resolve(strict=True)
    if args.position_width != 32 and not args.position_tokenizer:
        parser.error("--position-width 64 requires a position tokenizer")
    if args.position_tokenizer:
        name = POSITION_BPE_MODELS[args.position_width]
    else:
        name = "amy_language.cognia"
    model = ROOT / "cognia" / name
    tokenizer = args.position_tokenizer.resolve(strict=True) if args.position_tokenizer else None
    rows = []
    position_splits = {**POSITION_CASES, "known": CAPACITY_CASES[:args.known_count],
                       "paraphrase": POSITION_PARAPHRASES,
                       "cup-train": [case for case in POSITION_CASES["train"] if case[1] == CUP_QUESTION],
                       "cup-validation": [case for case in POSITION_CASES["validation"] if case[1] == CUP_QUESTION]}
    if args.split == "multi-object-train":
        position_splits[args.split] = load_position_split(ROOT / "datasets/amy-czech", "train", "multi-object")
    if args.split.startswith("starter-cup-"):
        split = args.split.removeprefix("starter-cup-")
        position_splits[args.split] = load_position_split(ROOT / "datasets/amy-czech", split, skill="starter_cup")
    cases = CASES if args.suite == "home" else [
        ("poloha-doma", position_prompt(scene, question, args.question_first), answer)
        for scene, question, answer in position_splits[args.split]
    ]
    server = utf8_server(runner, model, checkpoint, tokenizer) if args.transport == "http" else nullcontext()
    justification = POSITION_JUSTIFICATION_RANGES.get(args.split, ()) if args.suite == "position" else ()
    with server as url:
        for index, (theme, question, target) in enumerate(cases):
            prompt = position_chat_prompt(question, args.compact_chat) if args.chat_format else question + " "
            limit = 64 if index in justification else 32
            completion, status = generate(prompt, runner, model, checkpoint, tokenizer, url, limit)
            if args.suite == "position":
                first_sentence = re.split(r"[.!?\n]|<\|end\|>", completion, maxsplit=1)[0].strip()
                matched = first_sentence.casefold() == target.rstrip(".!?").casefold()
            else:
                matched = bool(re.search(rf"\b{re.escape(target)}\b", completion.casefold()))
            rows.append({"lesson": theme, "prompt": question, "target": target,
                         "completion": completion, "target_present": matched, "runner_status": status})
    run = ROOT / "snapshots/transformer" / f"home-dialogue-{uuid4().hex}"
    run.mkdir(parents=True)
    matches = sum(row["target_present"] for row in rows)
    report = {
        "schema": "amy-home-dialogue-probe-v1",
        "suite": args.suite,
        "split": args.split,
        "chat_format": args.chat_format,
        "compact_chat": args.compact_chat,
        "question_first": args.question_first,
        "transport": args.transport,
        "checkpoint_sha256": hashlib.sha256(checkpoint.read_bytes()).hexdigest(),
        "tokenizer_sha256": hashlib.sha256(tokenizer.read_bytes()).hexdigest() if tokenizer else None,
        "max_new_tokens": 32, "target_matches": matches, "cases": rows,
        "context_overflows": sum(row["runner_status"] == "context_overflow" for row in rows),
    }
    if args.suite == "position" and args.split == "test":
        unknown = []
        by_question = {}
        gate_rows = rows[:len(POSITION_GATE_CASES)]
        for (_, question, answer), row in zip(POSITION_GATE_CASES, gate_rows):
            if answer == "Nevím.":
                unknown.append(row["target_present"])
            else:
                by_question.setdefault(question, []).append(row["target_present"])
        gate_matches = sum(row["target_present"] for row in gate_rows)
        passed = gate_matches >= 5 and len(unknown) == 2 and all(unknown) and any(
            len(pair) == 2 and all(pair) for pair in by_question.values()
        )
        report["position_gate_passed"] = passed
        report["position_gate_matches"] = gate_matches
        report["position_gate_total"] = len(gate_rows)
        print(f"Position test gate passed: {passed} ({gate_matches}/{len(gate_rows)})")
    if args.suite == "position":
        if justification:
            report["justification"] = {
                "max_new_tokens": 64,
                "confirmation_exact": sum(rows[i]["target_present"] for i in justification[::2]),
                "revision_exact": sum(rows[i]["target_present"] for i in justification[1::2]),
                "total_per_kind": len(justification) // 2,
            }
        if args.split in POSITION_CONTRAST_RANGES:
            contrast_rows = [rows[index] for index in POSITION_CONTRAST_RANGES[args.split]]
            report["contrast_locations"] = {
                "correct": sum(row["target_present"] for row in contrast_rows), "total": len(contrast_rows)
            }
        by_answer = {}
        train_forms = set().union(*(word_forms(" ".join(case)) for case in POSITION_CASES["train"]))
        by_prompt_vocabulary = {
            "all_forms_in_training": {"correct": 0, "total": 0},
            "has_forms_outside_training": {"correct": 0, "total": 0},
        }
        for row in rows:
            counts = by_answer.setdefault(row["target"], {"correct": 0, "total": 0})
            counts["total"] += 1
            counts["correct"] += row["target_present"]
            row["prompt_forms_outside_training"] = sorted(word_forms(row["prompt"]) - train_forms)
            row["target_forms_outside_training"] = sorted(word_forms(row["target"]) - train_forms)
            key = "has_forms_outside_training" if row["prompt_forms_outside_training"] else "all_forms_in_training"
            by_prompt_vocabulary[key]["total"] += 1
            by_prompt_vocabulary[key]["correct"] += row["target_present"]
        report["by_expected_answer"] = by_answer
        report["by_prompt_vocabulary"] = by_prompt_vocabulary
    path = run / "report.json"
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    metric = "Exact first answer" if args.suite == "position" else "Expected phrase present"
    print(f"{metric}: {matches}/{len(rows)}")
    if report["context_overflows"]:
        print(f"Context overflows: {report['context_overflows']}")
    print(path)


if __name__ == "__main__":
    main()

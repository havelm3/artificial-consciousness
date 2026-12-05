"""Evaluate one-head masks on Amy's frozen 128-wide Cognia checkpoint."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import re
import struct
import subprocess
import sys
from pathlib import Path
from uuid import uuid4


ROOT = Path(__file__).resolve().parents[1]


def checksum(data):
    value = 1469598103934665603
    for byte in data:
        value = ((value ^ byte) * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return value


def attention_outputs(data):
    magic, version, endian, reserved, manifest_size, payload_size, _ = struct.unpack_from(
        "<8sHHIQQQ", data
    )
    payload_start = 40 + manifest_size
    if (magic, version, endian, reserved) != (b"COGNCTM1", 1, 0x4C45, 0):
        raise ValueError("Expected a version 1 Cognia model artifact")
    if len(data) != payload_start + payload_size:
        raise ValueError("Unexpected artifact size")
    header = bytearray(data[:40])
    stored_hash, = struct.unpack_from("<Q", header, 32)
    if checksum(header[:32] + bytes(8) + data[40:]) != stored_hash:
        raise ValueError("Invalid source artifact checksum")
    cursor = 49
    if data[48]:
        length, = struct.unpack_from("<I", data, cursor)
        cursor += 4 + length
    count, = struct.unpack_from("<I", data, cursor)
    cursor += 4
    outputs = {}
    for _ in range(count):
        length, = struct.unpack_from("<I", data, cursor)
        cursor += 4
        name = data[cursor:cursor + length].decode("ascii")
        cursor += length
        dtype, rank = struct.unpack_from("<BI", data, cursor)
        cursor += 5
        shape = struct.unpack_from(f"<{rank}Q", data, cursor)
        cursor += rank * 8
        offset, size = struct.unpack_from("<QQ", data, cursor)
        match = re.fullmatch(r"layers\.([0-3])\.attention_output", name)
        if match:
            if (dtype, shape, size) != (1, (128, 128), 128 * 128 * 8):
                raise ValueError(f"Unexpected tensor layout for {name}")
            outputs[int(match[1])] = (payload_start + offset, size, cursor + 16)
        cursor += 24
    if cursor != payload_start or len(outputs) != 4:
        raise ValueError("Expected four attention output projections")
    return outputs


def mask_head(source, projection, head):
    data = bytearray(source)
    offset, size, hash_offset = projection
    # Each head contributes 16 contiguous input columns to the row-major projection.
    for row in range(128):
        start = offset + (row * 128 + head * 16) * 8
        data[start:start + 16 * 8] = bytes(16 * 8)
    struct.pack_into("<Q", data, hash_offset, checksum(data[offset:offset + size]))
    struct.pack_into("<Q", data, 32, 0)
    struct.pack_into("<Q", data, 32, checksum(data))
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("tokenizer", type=Path)
    parser.add_argument("--layers", type=int, nargs="+", choices=range(4), default=range(4))
    parser.add_argument("--workers", type=int, choices=range(1, 5), default=1)
    parser.add_argument("--skip-baseline", action="store_true")
    parser.add_argument("--combined", action="append", metavar="LAYER:HEAD",
                        help="Evaluate one checkpoint with all specified heads masked.")
    args = parser.parse_args()
    masks = []
    for item in args.combined or ():
        if not re.fullmatch(r"[0-3]:[0-7]", item):
            parser.error("--combined requires a layer 0–3 and a head 0–7")
        layer, head = map(int, item.split(":"))
        masks.append((layer, head))
    source = args.checkpoint.read_bytes()
    outputs = attention_outputs(source)
    run = ROOT / "snapshots/transformer" / f"position-head-ablation-{uuid4().hex}"
    run.mkdir(parents=True)
    print(run, flush=True)

    def evaluate(label, checkpoint):
        command = [
            sys.executable, "-X", "utf8", str(ROOT / "training/probe_home_dialogue.py"),
            str(checkpoint.resolve()), "--suite", "position", "--chat-format", "--compact-chat",
            "--question-first", "--split", "validation", "--position-tokenizer",
            str(args.tokenizer.resolve()), "--position-width", "128", "--cuda",
        ]
        log = run / f"{label}.log"
        with log.open("w", encoding="utf-8") as output:
            result = subprocess.run(command, cwd=ROOT, stdout=output, stderr=subprocess.STDOUT)
        print(f"{label}: {log.read_text(encoding='utf-8').strip()}", flush=True)
        result.check_returncode()

    def evaluate_layer(layer):
        for head in range(8):
            label = f"layer-{layer}-head-{head}"
            checkpoint = run / f"{label}.ctm"
            checkpoint.write_bytes(mask_head(source, outputs[layer], head))
            evaluate(label, checkpoint)

    if not args.skip_baseline:
        evaluate("baseline", args.checkpoint)
    if masks:
        label = "combined-" + "-".join(f"l{layer}h{head}" for layer, head in masks)
        checkpoint = run / f"{label}.ctm"
        data = source
        for layer, head in masks:
            data = mask_head(data, outputs[layer], head)
        checkpoint.write_bytes(data)
        evaluate(label, checkpoint)
        return
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        list(executor.map(evaluate_layer, dict.fromkeys(args.layers)))


if __name__ == "__main__":
    main()

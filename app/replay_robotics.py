"""Re-evaluate simulated robotics decisions saved in a runtime snapshot."""
import argparse
import json
from pathlib import Path

from .robotics import evaluate


def replay(snapshot: dict) -> int:
    if snapshot.get("schema") != "amy-runtime-state-v1":
        raise ValueError("Neznámé schéma snapshotu.")
    count = 0
    for event in snapshot["events"]:
        record = event["data"]
        if event["source"] != "ACTION" or "scenario" not in record:
            continue
        scenario = record["scenario"]
        result = evaluate(
            record["requested"],
            human_risk=scenario.get("human_risk"),
            inaction_risk=scenario.get("inaction_risk"),
            human_command=scenario.get("human_command", False),
            robot_risk=scenario.get("robot_risk"),
        )
        expected = (record["decision"], record["law"], record["warn"])
        if (result.action, result.law, result.warn) != expected:
            raise ValueError(f"{event['time']}: rozhodnutí pro {record['requested']} se liší.")
        if "reason" in record and result.reason != record["reason"]:
            raise ValueError(f"{event['time']}: důvod rozhodnutí se liší.")
        count += 1
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    args = parser.parse_args()
    try:
        count = replay(json.loads(args.snapshot.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"{error}\n")
    if not count:
        parser.exit(1, "Snapshot neobsahuje rozhodnutí simulace.\n")
    print(f"Ověřeno rozhodnutí: {count}")


if __name__ == "__main__":
    main()

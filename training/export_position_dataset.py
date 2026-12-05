"""Export the home position curriculum as a versioned Hugging Face dataset."""

import hashlib
import json
from pathlib import Path

from czech_words import word_forms
from home_position import (
    CUP_QUESTION, POSITION_CASES, POSITION_CONTRAST_RANGES, POSITION_GATE_CASES, POSITION_PARAPHRASES,
    POSITION_BATHROOM_TRAIN_RANGE, POSITION_INFERENCE_TRAIN_RANGE, POSITION_TIME_RANGES, position_prompt,
    POSITION_ROOM_MOVE_RANGES, POSITION_RETURN_RANGES, POSITION_MOVE_ORDER_RANGES, POSITION_TIME_QUESTION_RANGES,
    POSITION_ENTRYWAY_RANGES, POSITION_OBJECT_QUESTION_RANGES, POSITION_SHARED_LOCATION_RANGES,
    POSITION_CONTAINER_RANGES, POSITION_OTHER_CONTAINER_RANGES, POSITION_CORRECTION_RANGES,
    POSITION_REJECTED_ANSWERS, POSITION_JUSTIFICATION_RANGES,
)


DATASET = Path(__file__).resolve().parents[1] / "datasets" / "amy-czech"
DOMAIN = "home-location"


def export():
    files = {}
    seen = set()
    splits = {**POSITION_CASES, "paraphrase": POSITION_PARAPHRASES}
    original_training = POSITION_CASES["train"][:POSITION_CONTRAST_RANGES["train"].start]
    original_forms = set().union(*(word_forms(" ".join(case)) for case in original_training))
    for split, cases in splits.items():
        for index, (scene, question, answer) in enumerate(cases):
            user = position_prompt(scene, question, question_first=True)
            identity = hashlib.sha256(user.encode("utf-8")).hexdigest()
            normalized = " ".join(user.casefold().split())
            if normalized in seen:
                raise ValueError(f"Repeated prompt in {split}: {user}")
            seen.add(normalized)
            # These are curriculum blocks, not empirical difficulty scores.
            if split == "train":
                difficulty = "multi-object" if index >= 184 else "context" if index >= 56 else "intro"
            else:
                original_count = {"validation": 7, "test": len(POSITION_GATE_CASES), "paraphrase": 2}[split]
                difficulty = ("intro" if index < original_count else
                              "context" if index < original_count + 12 else "multi-object")
            skills = ["answer_unknown" if answer == "Nevím." else "locate_from_context"]
            if answer.endswith("?"):
                skills = ["ask_for_location_clue"]
            if index in POSITION_CONTRAST_RANGES.get(split, ()):
                new_forms = word_forms(f"{user} {answer}") - original_forms
                if new_forms:
                    raise ValueError(f"New word forms in contrast case {split}:{index}: {sorted(new_forms)}")
                difficulty = "context"
                skills.append("contrast_locations")
                if question == CUP_QUESTION:
                    skills.append("starter_cup")
            if split == "train" and 174 <= index < 184:
                skills.append("instruction_vs_outcome")
            if split == "train" and index in POSITION_INFERENCE_TRAIN_RANGE:
                skills.append("infer_cup_location")
            if split == "train" and index in POSITION_BATHROOM_TRAIN_RANGE:
                skills.append("bathroom_towel")
            if index in POSITION_TIME_RANGES.get(split, ()):
                skills.append("track_location_over_time")
            if index in POSITION_ROOM_MOVE_RANGES.get(split, ()):
                skills.append("track_move_between_rooms")
            if index in POSITION_RETURN_RANGES.get(split, ()):
                skills.append("track_return_to_previous_location")
            if index in POSITION_MOVE_ORDER_RANGES.get(split, ()):
                skills.append("track_order_of_moves")
            if index in POSITION_TIME_QUESTION_RANGES.get(split, ()):
                skills.append("answer_location_at_requested_time")
            if index in POSITION_ENTRYWAY_RANGES.get(split, ()):
                skills.append("entryway_objects")
            if index in POSITION_OBJECT_QUESTION_RANGES.get(split, ()):
                skills.append("locate_requested_object")
            if index in POSITION_SHARED_LOCATION_RANGES.get(split, ()):
                skills.append("infer_shared_location")
            if index in POSITION_CONTAINER_RANGES.get(split, ()):
                skills.append("distinguish_container_from_surface")
            if index in POSITION_OTHER_CONTAINER_RANGES.get(split, ()):
                new_forms = word_forms(f"{user} {answer}") - original_forms - {"misce"}
                if new_forms:
                    raise ValueError(f"New word forms in container case {split}:{index}: {sorted(new_forms)}")
                skills.append("track_container_contents")
            if difficulty == "multi-object":
                skills.append("track_multiple_objects")
            if index in POSITION_CORRECTION_RANGES.get(split, ()):
                skills.append("revise_location_after_correction")
            if index in POSITION_JUSTIFICATION_RANGES.get(split, ()):
                offset = index - POSITION_JUSTIFICATION_RANGES[split].start
                skills.append("justify_correct_location" if offset % 2 == 0 else "justify_location_revision")
            group = "progression_gate" if split == "test" and index < len(POSITION_GATE_CASES) else split
            row = {
                "id": f"{DOMAIN}-{identity}",
                "domain": DOMAIN,
                "difficulty": difficulty,
                "skills": skills,
                "split": split,
                "evaluation_group": group,
                "source_index": index,
                "scene": scene,
                "question": question,
                "answer": answer,
                "messages": [{"role": "user", "content": user}, {"role": "assistant", "content": answer}],
            }
            if index in POSITION_CORRECTION_RANGES.get(split, ()):
                rejected = POSITION_REJECTED_ANSWERS[split][index - POSITION_CORRECTION_RANGES[split].start]
                if rejected == answer:
                    raise ValueError(f"Correction repeats the rejected answer in {split}:{index}")
                row["rejected_answer"] = rejected
            files.setdefault((difficulty, split), []).append(row)

    inventory = {}
    for (difficulty, split), rows in sorted(files.items()):
        relative = f"data/{DOMAIN}/{difficulty}/{split}.jsonl"
        path = DATASET / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
                        encoding="utf-8", newline="\n")
        inventory[relative] = {"rows": len(rows), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    (DATASET / "manifest.json").write_text(
        json.dumps({"schema_version": 1, "files": inventory}, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    print(f"Exported {len(seen)} scenes in {len(inventory)} files")


if __name__ == "__main__":
    export()

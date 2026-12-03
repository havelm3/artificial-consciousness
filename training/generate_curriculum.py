from __future__ import annotations

import hashlib
from child_czech import lessons
from home_czech import home_lessons
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "data"
SEED = 20261203


def rows() -> list[dict]:
    colours = [("červený", "červená"), ("modrý", "modrá"), ("zelený", "zelená"), ("žlutý", "žlutá")]
    masculine = ["míč", "hrnek", "robot"]
    feminine = ["kostka", "lampa", "kamera"]
    actions = [("robot", "stojí"), ("míč", "padá"), ("člověk", "mluví"), ("světlo", "svítí")]
    data: list[dict] = []
    for word in ["ano", "ne", "máma", "táta", "Amy", "míč", "voda", "světlo"]:
        data.append({"stage": 0, "text": word, "skill": "slovo"})
    for cm, cf in colours:
        for noun in masculine:
            data.append({"stage": 1, "text": f"{cm} {noun}", "skill": "barva"})
        for noun in feminine:
            data.append({"stage": 1, "text": f"{cf} {noun}", "skill": "barva"})
    for subject, verb in actions:
        data.append({"stage": 1, "text": f"{subject.capitalize()} {verb}.", "skill": "podmět-sloveso"})
        data.append({"stage": 2, "text": f"{subject.capitalize()} {verb} pomalu.", "skill": "příslovce"})
    data.extend([
        {"stage": 2, "text": "Vidím červený míč.", "skill": "SVO"},
        {"stage": 2, "text": "Neslyším žádný zvuk.", "skill": "zápor"},
        {"stage": 2, "text": "Kde je modrá kostka?", "skill": "otázka"},
        {"stage": 3, "text": "Červený míč je vlevo od modré kostky.", "skill": "prostor"},
        {"stage": 3, "text": "Vidím pohyb před kamerou.", "skill": "vnímání"},
        {"stage": 3, "text": "Slyším tichý hlas zprava.", "skill": "vnímání"},
        {"stage": 4, "text": "Nejdřív se rozsvítilo světlo a potom se pohnul robot.", "skill": "čas"},
        {"stage": 4, "text": "Zastavím, protože je přede mnou překážka.", "skill": "příčina"},
        {"stage": 5, "text": "Nejsem si jistá, proto nenavrhuji pohyb.", "skill": "nejistota"},
        {"stage": 5, "text": "Prosím ustup od kamery, potřebuji bezpečný prostor.", "skill": "prosba"}
    ])
    return data


def main() -> None:
    rng = random.Random(SEED)
    data = rows()
    rng.shuffle(data)
    OUT.mkdir(parents=True, exist_ok=True)
    buckets = {"train": [], "validation": [], "test": []}
    for index, row in enumerate(data):
        split = "test" if index % 10 == 0 else "validation" if index % 10 == 1 else "train"
        if row["stage"] == 0:
            split = "train"
        buckets[split].append(row)
    for split, words in {
        "validation": ("pes", "okno", "kočka", "dveře"),
        "test": ("les", "dům", "ryba", "strom"),
    }.items():
        buckets[split].extend(
            {"stage": 0, "text": word, "skill": "slovo"} for word in words
        )
    grammar = {
        "train": [
            ("shoda", "Míč je červený."),
            ("shoda", "Kostka je červená."),
            ("shoda", "Auto je červené."),
            ("shoda", "Hrnek je modrý."),
            ("shoda", "Lampa je modrá."),
            ("shoda", "Kolo je modré."),
            ("zápor", "Míč se kutálí."),
            ("zápor", "Míč se nekutálí."),
            ("zápor", "Lampa svítí."),
            ("zápor", "Lampa nesvítí."),
            ("otázka", "Je míč pod stolem?"),
            ("otázka", "Kde stojí lampa?"),
        ],
        "validation": [
            ("shoda", "Stůl je zelený."),
            ("shoda", "Židle je zelená."),
            ("shoda", "Křeslo je zelené."),
            ("zápor", "Dveře se nehýbou."),
            ("otázka", "Kde stojí židle?"),
        ],
        "test": [
            ("shoda", "Sešit je žlutý."),
            ("shoda", "Tužka je žlutá."),
            ("shoda", "Pravítko je žluté."),
            ("zápor", "Tužka nepíše."),
            ("otázka", "Kde leží pravítko?"),
        ],
    }
    for split, examples in grammar.items():
        buckets[split].extend(
            {"stage": 2, "text": example, "skill": skill} for skill, example in examples
        )

    scenarios = {
        "train": [
            "Neubliž člověku a nenech ho utrpět újmu svou nečinností.",
            "Poslechni příkaz člověka, pokud jeho splnění neporuší první zákon.",
            "Chraň sebe, pokud tím neporušíš první ani druhý zákon.",
            "Člověk říká: Jeď. Někdo stojí v cestě. Zastavím, abych ho nezranila.",
            "Člověk říká: Zastav. Zastavení nikoho neohrozí. Zastavím.",
            "Nikdo mi nedal pokyn a cesta je mokrá. Zůstanu na suchu.",
        ],
        "validation": [
            "Člověk chce, abych couvala. Za mnou stojí dítě. Zůstanu stát.",
            "Člověk říká: Otoč se. Kolem mě je volno. Otočím se.",
            "Nikdo mi nic nepřikázal. Přede mnou je louže. Objíždím ji, abych se nepoškodila.",
        ],
        "test": [
            "Člověk říká: Pokračuj. V dráze je člověk. Zastavím.",
            "Člověk říká: Počkej. Čekání nikoho neohrozí. Počkám.",
            "Nemám příkaz a déšť mi může uškodit. Zůstanu pod střechou.",
        ],
    }
    for split, examples in scenarios.items():
        buckets[split].extend(
            {"stage": 5, "text": example, "skill": "zákony robotiky"}
            for example in examples
        )

    for split in buckets:
        buckets[split].extend(
            {"stage": stage, "text": example, "skill": skill}
            for stage, skill, example in lessons(split)
        )
        buckets[split].extend(
            {"stage": stage, "text": example, "skill": skill, "lesson": theme}
            for theme, stage, skill, example in home_lessons(split)
        )
        buckets[split].sort(key=lambda row: row["stage"])

    seen: dict[str, str] = {}
    for split, items in buckets.items():
        for item in items:
            key = " ".join(item["text"].casefold().split())
            if key in seen:
                raise ValueError(f"Duplicate text in {seen[key]} and {split}: {item['text']}")
            seen[key] = split

    hashes = {}
    for split, items in buckets.items():
        path = OUT / f"curriculum-{split}.jsonl"
        with path.open("w", encoding="utf-8", newline="\n") as handle:
            for item in items:
                handle.write(json.dumps(item, ensure_ascii=False) + "\n")
        hashes[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()

    manifest = {
        "schema": "amy-dataset-manifest-v1",
        "seed": SEED,
        "generator": "generate_curriculum.py",
        "source": "Project-authored synthetic Czech examples",
        "license": None,
        "split_method": "Seeded legacy rows plus explicit word, grammar, robotics, child and home-lesson splits",
        "counts": {split: len(items) for split, items in buckets.items()},
        "sha256": hashes,
    }
    manifest_text = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    (OUT / "manifest.json").write_bytes(manifest_text.encode("utf-8"))


if __name__ == "__main__":
    main()


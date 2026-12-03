"""Individually written Czech examples for short beginner lessons at home."""

EXAMPLES = {
    "train": [
        (0, "pojmenování", "hruška"),
        (0, "pojmenování", "deka"),
        (0, "pojmenování", "mýdlo"),
        (0, "pojmenování", "talíř"),
        (0, "pojmenování", "klubko"),
        (0, "pojmenování", "láhev"),
        (1, "popis", "zelená hruška"),
        (1, "popis", "měkká deka"),
        (1, "poloha", "pod stolem"),
        (1, "prosba", "ještě kousek"),
        (2, "pád", "Rozkrojím zralou hrušku."),
        (2, "shoda", "Po koupání je zem mokrá."),
        (2, "shoda", "Mýdlo je kluzké."),
        (2, "činnost", "Na talíř dám dva kousky."),
        (2, "zápor", "Deka mi nespadla."),
        (2, "otázka", "Je v láhvi ještě voda?"),
        (3, "poloha", "Klubko se zakutálelo pod židli."),
        (3, "poloha", "Sáček visí na klice."),
        (3, "poloha", "Boty si odložím hned za dveřmi."),
        (4, "čas", "Nejdřív si umyju ruce. Pak si sednu ke stolu."),
        (4, "příčina", "Beru si deku, protože je mi zima."),
        (5, "dialog", "Dáš si půlku hrušky? Prosím jen malý kousek."),
        (5, "dialog", "Kdo rozsvítil v předsíni? Já, hledám boty."),
        (5, "dialog", "Slyšíš to kapání? Ano, v kuchyni teče kohoutek."),
    ],
    "validation": [
        (0, "pojmenování", "šála"),
        (0, "pojmenování", "peříčko"),
        (1, "popis", "prázdný kbelík"),
        (1, "poloha", "u věšáku"),
        (2, "shoda", "Šála je ještě vlhká."),
        (2, "pád", "Do misky dám meruňku."),
        (2, "zápor", "V kbelíku nic není."),
        (3, "poloha", "Z polštáře vyčnívá peříčko."),
        (4, "čas", "Šálu pověsím, až přijdu domů."),
        (5, "dialog", "Je meruňka měkká? Ano, můžeme ji sníst."),
    ],
    "test": [
        (0, "pojmenování", "ponožka"),
        (0, "pojmenování", "meloun"),
        (1, "popis", "mokrá houba"),
        (1, "poloha", "za pračkou"),
        (2, "shoda", "Ponožka je čistá."),
        (2, "pád", "Na svačinu si vezmu meloun."),
        (2, "zápor", "Koště dnes nepotřebuju."),
        (3, "poloha", "Houba leží na okraji dřezu."),
        (4, "příčina", "Vezmu hadr, protože jsem rozlil vodu."),
        (5, "dialog", "Kam mám dát čisté ponožky? Do spodní zásuvky."),
    ],
}


def lessons(split):
    return iter(EXAMPLES[split])

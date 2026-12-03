"""Short Czech lessons built from concrete, familiar objects."""

# Nominative, accusative, agreeing adjective, adjective in the accusative.
VOCABULARY = {
    "train": [
        ("banán", "banán", "žlutý", "žlutý"),
        ("jablko", "jablko", "červené", "červené"),
        ("hruška", "hrušku", "zelená", "zelenou"),
        ("citron", "citron", "žlutý", "žlutý"),
        ("deka", "deku", "měkká", "měkkou"),
        ("polštář", "polštář", "měkký", "měkký"),
        ("mýdlo", "mýdlo", "bílé", "bílé"),
        ("miska", "misku", "malá", "malou"),
        ("talíř", "talíř", "kulatý", "kulatý"),
        ("kolej", "kolej", "dlouhá", "dlouhou"),
        ("vlak", "vlak", "dlouhý", "dlouhý"),
        ("klubko", "klubko", "kulaté", "kulaté"),
        ("žebřík", "žebřík", "vysoký", "vysoký"),
        ("láhev", "láhev", "plná", "plnou"),
        ("vědro", "vědro", "prázdné", "prázdné"),
        ("sáček", "sáček", "lehký", "lehký"),
    ],
    "validation": [
        ("šála", "šálu", "teplá", "teplou"),
        ("kbelík", "kbelík", "prázdný", "prázdný"),
        ("peříčko", "peříčko", "lehké", "lehké"),
        ("meruňka", "meruňku", "oranžová", "oranžovou"),
    ],
    "test": [
        ("ponožka", "ponožku", "čistá", "čistou"),
        ("meloun", "meloun", "velký", "velký"),
        ("koště", "koště", "dlouhé", "dlouhé"),
        ("houba", "houbu", "mokrá", "mokrou"),
    ],
}


def lessons(split):
    for noun, object_form, adjective, object_adjective in VOCABULARY[split]:
        name = noun.capitalize()
        yield 0, "pojmenování", noun
        yield 1, "popis", f"{adjective} {noun}"
        yield 2, "shoda", f"{name} je {adjective}."
        yield 2, "pád", f"Vidím {object_adjective} {object_form}."
        yield 2, "otázka", f"Je tady {noun}?"
        yield 2, "zápor", f"Nevidím {object_form}."
        yield 3, "poloha", f"{name} je vedle krabice."
        yield 3, "poloha", f"{name} je za dveřmi."
        yield 5, "dialog", f"Co vidíš? Vidím {object_form}."
        yield 5, "dialog", f"Kde je {noun}? Je vedle krabice."

"""Short, individually written scenes for the question 'Kde je…?'."""

# Each entry contains an observation, a question, and the expected short answer.
POSITION_CASES = {
    "train": [
        ("Na stole stojí hrnek s čajem.", "Kde je hrnek?", "Na stole."),
        ("Po mytí zůstal hrnek ve dřezu.", "Kde je hrnek?", "Ve dřezu."),
        ("Kočka spí na židli.", "Kde je kočka?", "Na židli."),
        ("Kočka se schovala pod postel.", "Kde je kočka?", "Pod postelí."),
        ("Máma dala talíř do skříně.", "Kde je talíř?", "Ve skříni."),
        ("Talíř leží vedle lžíce.", "Kde je talíř?", "Vedle lžíce."),
        ("Míč se zakutálel pod gauč.", "Kde je míč?", "Pod gaučem."),
        ("U dveří leží míč.", "Kde je míč?", "U dveří."),
        ("Na lince vidím jen talíř.", "Kde je nůž?", "Nevím."),
        ("Dívám se na prázdnou židli.", "Kde je kočka?", "Nevím."),
        ("V předsíni stojí boty.", "Kde je klobouk?", "Nevím."),
        ("Na posteli leží deka.", "Kde je míč?", "Nevím."),
    ],
    "validation": [
        ("V koupelně visí ručník u umyvadla.", "Kde je ručník?", "U umyvadla."),
        ("Čistý ručník čeká na pračce.", "Kde je ručník?", "Na pračce."),
        ("Pod stolem leží kostka.", "Kde je kostka?", "Pod stolem."),
        ("Vidím jen otevřené dveře.", "Kde je ručník?", "Nevím."),
    ],
    "test": [
        ("Vedle misky je jablko.", "Kde je jablko?", "Vedle misky."),
        ("Táta uložil jablko do lednice.", "Kde je jablko?", "V lednici."),
        ("Na stole vidím hrnek a lžíci.", "Kde je jablko?", "Nevím."),
        ("Knížka leží na polštáři.", "Kde je knížka?", "Na polštáři."),
        ("Pod lampou zůstala otevřená knížka.", "Kde je knížka?", "Pod lampou."),
        ("Na polštáři je jen deka.", "Kde je knížka?", "Nevím."),
    ],
}


def position_prompt(scene, question):
    return f"{scene} {question}"


def position_chat_prompt(text):
    return f"<|user|>\n{text}\n<|eot|>\n<|assistant|>\n"

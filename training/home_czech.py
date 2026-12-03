"""Beginner lessons built around familiar routines at home."""

# Each entry contains a word, a short phrase, an action and a question with an answer.
HOME_LESSONS = {
    "kuchyne": {
        "train": [
            ("rohlík", "čerstvý rohlík", "Jím rohlík.", "Co jíš? Jím rohlík."),
            ("mléko", "teplé mléko", "Piju mléko.", "Co piješ? Piju mléko."),
            ("lžíce", "malá lžíce", "Mám lžíci.", "Máš lžíci? Ano, mám lžíci."),
            ("polévka", "teplá polévka", "Jím polévku.", "Chceš polévku? Ano, prosím."),
        ],
        "validation": [
            ("čaj", "teplý čaj", "Čaj už vychladl.", "Naliješ mi čaj? Ano, podej mi hrnek."),
            ("chléb", "čerstvý chléb", "Mažu si chléb.", "Co si dáš k večeři? Chléb s máslem."),
        ],
        "test": [
            ("kakao", "teplé kakao", "Piju kakao.", "Co piješ? Piju kakao."),
            ("sýr", "měkký sýr", "Sýr je v lednici.", "Kde najdu sýr? Podívej se do lednice."),
        ],
    },
    "koupelna": {
        "train": [
            ("kartáček", "modrý kartáček", "Beru kartáček.", "Kde je kartáček? Je u umyvadla."),
            ("ručník", "čistý ručník", "Suším si ruce.", "Máš ručník? Ano, tady je."),
            ("umyvadlo", "bílé umyvadlo", "Myju si ruce.", "Kde si myješ ruce? U umyvadla."),
            ("pasta", "zubní pasta", "Čistím si zuby.", "Co děláš? Čistím si zuby."),
        ],
        "validation": [
            ("vana", "bílá vana", "Napouštím vanu.", "Je voda ve vaně teplá? Je tak akorát."),
            ("hřeben", "malý hřeben", "Češu si vlasy.", "Co děláš? Češu si vlasy."),
        ],
        "test": [
            ("sprcha", "teplá sprcha", "Jsem ve sprše.", "Kde jsi? Jsem ve sprše."),
            ("žínka", "měkká žínka", "Držím žínku.", "Co držíš? Držím žínku."),
        ],
    },
    "pokoj": {
        "train": [
            ("postel", "měkká postel", "Ležím v posteli.", "Kde ležíš? Ležím v posteli."),
            ("pyžamo", "teplé pyžamo", "Oblékám si pyžamo.", "Máš pyžamo? Ano, mám pyžamo."),
            ("knížka", "malá knížka", "Čtu si knížku.", "Co čteš? Čtu si knížku."),
            ("skříň", "velká skříň", "Zavírám skříň.", "Kde je pyžamo? Je ve skříni."),
        ],
        "validation": [
            ("peřina", "teplá peřina", "Jsem pod peřinou.", "Kde jsi? Jsem pod peřinou."),
            ("panenka", "malá panenka", "Hraju si s panenkou.", "S čím si hraješ? S panenkou."),
        ],
        "test": [
            ("plyšák", "měkký plyšák", "Plyšák spadl na zem.", "Kde máš plyšáka? Už ho držím."),
            ("budík", "malý budík", "Budík zvoní.", "Co zvoní? Zvoní budík."),
        ],
    },
    "obyvak": {
        "train": [
            ("pohovka", "měkká pohovka", "Sedím na pohovce.", "Kde sedíš? Sedím na pohovce."),
            ("gauč", "měkký gauč", "Ležím na gauči.", "Kde je táta? Leží na gauči."),
            ("závěs", "modrý závěs", "Odtahuju závěs.", "Co děláš? Odtahuju závěs."),
            ("koberec", "měkký koberec", "Stojím na koberci.", "Kde stojíš? Stojím na koberci."),
        ],
        "validation": [
            ("obraz", "velký obraz", "Obraz visí na zdi.", "Kde je obraz? Je na zdi."),
            ("rádio", "malé rádio", "Poslouchám rádio.", "Co posloucháš? Poslouchám rádio."),
        ],
        "test": [
            ("televize", "velká televize", "Vypínám televizi.", "Co vypínáš? Vypínám televizi."),
            ("váza", "modrá váza", "Váza stojí na stole.", "Kde je váza? Je na stole."),
        ],
    },
}


def home_lessons(split):
    for theme, groups in HOME_LESSONS.items():
        for word, phrase, sentence, dialogue in groups[split]:
            yield theme, 0, "pojmenování", word
            yield theme, 1, "popis", phrase
            yield theme, 2, "běžná činnost", sentence
            yield theme, 5, "dialog", dialogue

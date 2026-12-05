# Datové sady a výukové experimenty Amy

Balíček [Amy Czech](../datasets/amy-czech/README.md) dělí data podle
domény a obtížnosti. Dovednosti jsou značky v JSONL. Jeden příklad
může procvičovat více dovedností a ve splitu přitom existuje právě jednou.

## Aktualizace dat

Zdroj domácích scén je `training/home_position.py`. Po úpravě spusť
z kořene projektu `python -X utf8 training/export_position_dataset.py`.
Export zachová splity a původní pořadí při načtení. Pokud změníš hranice
výukových bloků nebo počty scén, aktualizuj klasifikaci v exportéru
a přehled v kartě. Audituj nové scény proti ostatním splitům. Do Gitu
patří zdroj, nový export s manifestem a případná změna karty.

## Lokální výuka z JSONL

```powershell
python training/train_language.py --lesson poloha-doma --stage 5 --assistant-only --compact-chat --question-first --position-data datasets/amy-czech --position-difficulty multi-object --position-skill track_multiple_objects --steps 32
```

Pro navázání přidej `--init`, odpovídající `--position-tokenizer` a
`--position-width` podle původního běhu. Bez filtrů se použije celý
tréninkový split. Filtry obtížnosti a dovednosti se kombinují a
uplatní se pouze na trénink. Validace se načte celá. Bez `--position-data`
trénink použije dosavadní vstup. Manifest běhu zaznamenává volbu dat,
filtry a hashe výsledných korpusů.

Dovednost `revise_location_after_correction` obsahuje rozhovory,
ve kterých Amy uvede chybnou polohu a druhý mluvčí ji opraví.
Obě repliky jsou ve vstupní scéně. Opravená odpověď je v poli
`answer` a chybná v poli `rejected_answer`. Stávající trenér
používá `answer` jako cíl. Hodnota `rejected_answer` je anotace
pro samostatný porovnávací trénink.
Na validaci sleduj přesnou shodu, opakování původní chyby a obě
odpovědi ve dvojici se stejným chybným tipem a různými opravami.

Dovednosti `justify_correct_location` a `justify_location_revision`
mají stejný výchozí děj a dvě předchozí odpovědi Amy. Otázka
„proč“ se ptá na odpověď, kterou Amy právě vyslovila. Správný
výsledek uvede doloženou polohu a ve stejné větě vysvětlí stopu
v popisu. Druhý mluvčí při otázce nepřidává nový údaj o poloze.

V dalších iteracích sbírej také odpovědi přímo z rozhovoru s
referenční Amy. U srozumitelné věcné chyby ukaž Amy stopu v ději
a zopakuj otázku. Do kontextu opravné scény ulož její skutečnou
první odpověď a učitelovu opravu. Cílem je doložená krátká
odpověď. Nesrozumitelnou repliku ulož jen do surového přepisu.
Část celých dějů vyhraď pro validaci před tréninkem a porovnej
odpovědi před opravou a po ní.

Volba `--cuda` použije nainstalovaný CUDA trenér Cognia.
Pro delší dialogy v řadě o šířce 128 lze použít `--sequence-length 256`.
Volba `--eval-windows` umožňuje použít pevný počet validačních oken.
Při srovnání ztráty zachovej stejný počet oken i validační korpus.
Pro porovnání dvou rychlostí učení zachovej stejný výběr scén, počet kroků, seed,
výchozí checkpoint a backend. Výsledky porovnej i podle přesných
odpovědí na oddělených scénách pro jednotlivá témata.

Výuku lze vést od jednoduchých scén ke sledování více předmětů nebo
zacílit krátký běh na jednu dovednost. Pro kontrolní srovnání začni
stejným checkpointem a ponech formát, tokenizer, rozpočet kroků
a validaci. Do deníku zapiš přesnost na známých scénách, přenos do
nových situací a případný propad dříve zvládnuté dovednosti.
Sonda `probe_home_dialogue.py --suite position --split multi-object-train`
měří 39 scén z příslušného JSONL bloku. Překročení kontextu vykazuje
samostatně a počítá je jako nezodpovězené případy v celkovém skóre.

## Slovní zásoba v současné etapě

| Sada | Trénink | Validace | Test | Parafráze | Sjednocení |
|---|---:|---:|---:|---:|---:|
| Amy `home-location` | 778 | 160 | 150 | 14 | 843 |
| Starší české kurikulum | 339 | 149 | 127 | | 491 |

Tabulka uvádí výchozí měření před přidáním kontrastního bloku.
Počítáme různé slovní tvary z textu obou tahů Amy a z pole `text`
staršího kurikula. Text normalizujeme do NFC a sjednotíme velikost
písmen. Počítáme souvislé úseky písmen bez číslic a interpunkce
a zachováváme diakritiku. Například „hrnek“ a „hrnku“ jsou dva tvary.
Výchozí tréninková sada Amy má 223 scén a 476 tvarů se v ní vyskytuje
jednou. Její validace obsahuje 36 tvarů mimo trénink, test 32 a parafráze 1.

V první lekci nové řady se tréninkové scény skládají ze slovních tvarů,
které už jsou v tréninkovém splitu Amy. Před přidáním scén porovnej jejich
tvary se sadou před úpravou. Pozorování a děj se mohou měnit při
zachování slovní zásoby. Pro srovnání běhů použij stejný tokenizer.
Sonda polohy ukládá `by_prompt_vocabulary` se skóre podle přítomnosti
tvarů mimo tréninkovou sadu. U každé scény uvede tyto tvary zvlášť pro
vstup a očekávanou odpověď. Srovnávací slovník vychází z celého
tréninkového splitu domény.

Pro cílený běh na vyvážených scénách použij `--position-skill contrast_locations`.
Tréninkový blok má dvě scény pro každou kombinaci předmětu a odpovědi.
Validační a testový blok mají po jedné oddělené scéně. Sonda vykazuje
skóre kontrastního bloku v poli `contrast_locations`. Pro ověření efektu
vyvážení sleduj také výsledky u obou známých poloh a chybějícího údaje.

Sonda `probe_position_choices.py --when --subtract-question-only`
porovná dva časy z každého odděleného děje podle ztráty odpovědí.
Report obsahuje skóre s dějem i ztráty pro samotnou otázku.
Při srovnání s volnou odpovědí uveď také počet celých správných dvojic.
Volba `--what` stejnou metodou porovná dva předměty
ze čtyř oddělených dvojic s otázkou „Co jsem přenesl/a?“.

## Nový běh od začátku

Nová řada checkpointů začíná s náhodnými vahami a stávajícím českým
tokenizerem. Deklarace `cognia/amy_position_bpe_continual.cognia` má
čtyři vrstvy, šířku 128 a kontext 256 tokenů. Šířku zvol v trenéru
i sondě přes `--position-width 128`.

První lekce `--position-skill starter_cup` začala s 15 scénami s hrnkem.
Každá ze tří odpovědí má stejný počet příkladů. Pomocí
`--split starter-cup-validation` měř samostatně tři oddělené příklady.
Pro sledování širšího přenosu a retence používej i úplnou validaci
a v dalších doménách zachovej validační sady dřívějších lekcí.

Tematický blok `--position-skill infer_cup_location` procvičuje
polohu hrnku při snídani, mytí nádobí a přesouvání věcí. Amy hledá
polohu podle zájmena, společného přesunu, posledního pozorování nebo
podle toho, který předmět zůstal na místě. Když scéna dokládá jen
poslední známou polohu, odpověď začíná „Naposledy byl…“.
Dosavadní validace s „Nevím“ slouží i ke srovnání s dřívějšími běhy.

V každé iteraci přidej zpravidla 16 ručně psaných tréninkových scén.
Střídej děj i otázky a při procvičování rozdílů používej dvojice scén
se stejným pozorováním a jiným cílovým předmětem. Zaznamenej případné
nové slovní tvary a před tréninkem zkontroluj překryv splitů.
Začni kombinováním známých slov. Nové slovo přidej, když má jasnou
roli v dané lekci, a procvič ho v několika různých situacích.
Chroma slouží jako inspirace pro styl krátkých výměn.

Pravidelně zařazuj blízká domácí témata i při chybách. Lekce
`--position-skill bathroom_towel` přidává polohu ručníku u umyvadla
a na pračce a vrací hrnek do společných scén. Při dalších lekcích
opakuj starší vztahy v nových situacích. Na stejných oddělených
validačních scénách měř nové i starší dovednosti. Test použij až
na vybraný checkpoint. Původní šestice slouží historickému srovnání.

## Hugging Face

Po výběru cílového repozitáře a licence nahraj obsah `datasets/amy-czech`
do kořene datasetového repozitáře. V kartě doplň licenční metadata
a po nahrání zkontroluj čtyři splity v Dataset Vieweru.
`load_dataset("vlastnik/nazev-datasetu", "home-location")` načte
konfiguraci definovanou v kartě.

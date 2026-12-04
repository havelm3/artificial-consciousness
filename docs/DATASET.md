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

Výuku lze vést od jednoduchých scén ke sledování více předmětů nebo
zacílit krátký běh na jednu dovednost. Pro kontrolní srovnání začni
stejným checkpointem a ponech formát, tokenizer, rozpočet kroků
a validaci. Do deníku zapiš přesnost na známých scénách, přenos do
nových situací a případný propad dříve zvládnuté dovednosti.
Sonda `probe_home_dialogue.py --suite position --split multi-object-train`
měří 39 scén z příslušného JSONL bloku. Překročení kontextu vykazuje
samostatně a počítá je jako nezodpovězené případy v celkovém skóre.

## Hugging Face

Po výběru cílového repozitáře a licence nahraj obsah `datasets/amy-czech`
do kořene datasetového repozitáře. V kartě doplň licenční metadata
a po nahrání zkontroluj čtyři splity v Dataset Vieweru.
`load_dataset("vlastnik/nazev-datasetu", "home-location")` načte
konfiguraci definovanou v kartě.

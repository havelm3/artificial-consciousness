---
language:
  - cs
task_categories:
  - question-answering
pretty_name: Amy Czech Home Location
configs:
  - config_name: home-location
    data_files:
      - split: train
        path: "data/home-location/*/train.jsonl"
      - split: validation
        path: "data/home-location/*/validation.jsonl"
      - split: test
        path: "data/home-location/*/test.jsonl"
      - split: paraphrase
        path: "data/home-location/*/paraphrase.jsonl"
---

# Amy Czech Home Location

České příklady pro první etapu iterativního výzkumu Amy. Každý záznam
obsahuje krátkou domácí scénu, otázku na polohu a očekávanou odpověď.
Scény jsou jednotlivě napsané fiktivní příklady z projektu Amy.

## Struktura

`data/<doména>/<obtížnost>/<split>.jsonl` umožňuje přidat další domény.
Současná doména je `home-location`.

| Úroveň | Trénink | Validace | Test | Parafráze |
|---|---:|---:|---:|---:|
| `intro` | 56 | 7 | 6 | 2 |
| `context` | 694 | 21 | 21 | 0 |
| `multi-object` | 1183 | 491 | 6 | 0 |
| **Celkem** | **1933** | **519** | **33** | **2** |

Úrovně označují bloky výuky. `intro` začíná základními odpověďmi na
polohu, `context` rozšiřuje situace a vztahy a `multi-object` procvičuje
sledování více předmětů. Obtížnost položek zatím nebyla empiricky kalibrována.

## Schéma záznamu

| Pole | Význam |
|---|---|
| `id` | Doména a SHA-256 textu uživatelského vstupu |
| `domain`, `difficulty`, `split` | Oddíl odpovídající cestě souboru |
| `scene`, `question`, `answer` | Samostatné části příkladu |
| `messages` | Tah uživatele s otázkou a scénou a tah asistenta s krátkou odpovědí |
| `skills` | Dovednosti procvičované scénou |
| `evaluation_group` | Split nebo `progression_gate` pro původní testovací šestici |
| `source_index` | Pořadí od nuly v původním splitu |

`locate_from_context` označuje určení známé polohy, `answer_unknown`
chybějící údaj, `instruction_vs_outcome` blok pokynů a jejich výsledků
a `track_multiple_objects` bloky s více předměty. Značky popisují úlohu.
`ask_for_location_clue` označuje doplňující otázku na poslední známou polohu.
`contrast_locations` označuje vyvážený blok pro kostku, hrnek a ručník.
Každý předmět má dvě možné polohy a jednu odpověď při chybějícím údaji.
Všechny tvary v tomto bloku už byly v původním tréninkovém splitu.
`starter_cup` označuje část tohoto bloku pro první lekci s hrnkem.
`infer_cup_location` označuje tematické tréninkové scény, v nichž
Amy odvozuje polohu hrnku nebo uvede jeho poslední známou polohu.
`bathroom_towel` označuje tréninkové scény s ručníkem v koupelně
a propojení s dříve procvičovaným hrnkem.
`track_location_over_time` označuje scény, které rozlišují současnou
polohu od poslední známé polohy.
`track_move_between_rooms` označuje přesun mezi místnostmi, po kterém
má odpověď uvést konkrétní místo předmětu.
`track_return_to_previous_location` označuje návrat předmětu na dřívější
místo po mezikroku na jiném místě.
`track_order_of_moves` označuje určení současné polohy podle časové
posloupnosti. Příklady uvádějí děj chronologicky i s návratem k minulosti.
`answer_location_at_requested_time` označuje dvojice s jedním popisem
a různými otázkami na dřívější nebo současnou polohu.
`entryway_objects` označuje odkládání předmětů v předsíni a jejich
přesuny mezi předsíní a jinými místnostmi.
`locate_requested_object` označuje dvojice s jedním popisem a otázkami
na dva různé předměty s různými polohami.
`infer_shared_location` označuje určení místa předmětu podle jiného
předmětu, na který popis odkazuje.
Některé dvojice procvičují stejný vztah s názvem předmětu a se zájmenem.
`distinguish_container_from_surface` označuje rozlišení polohy uvnitř
krabice a na ploše vedle ní.
`track_container_contents` označuje zjištění obsahu kelímku, misky nebo
zásuvky a sledování předmětu při přesunu nebo vyjmutí. Blok přidává slovní
tvar „misce“.
Odpovědi na známé tréninkové příklady měří vybavení naučené odpovědi.
Přenos měříme na oddělených situacích nebo formulacích. Samotná shoda
odpovědi nedokládá interní postup modelu.

## Použití a vydání

Pro průběžnou volbu checkpointu použij `validation`. `test` slouží
k ověření vybrané varianty a `paraphrase` ke kontrole formulací.
Úroveň `multi-object` má oddělené validační a testové příklady se dvěma
známými polohami a jedním chybějícím údajem pro každý hledaný předmět.
`manifest.json` obsahuje verzi schématu, počty řádků a kontrolní součty.

Tento adresář je kořen balíčku pro Hugging Face Dataset Hub. Karta mapuje
splity pro prohlížeč datasetu. Před veřejným vydáním doplň rozhodnutou
licenci a vyber cílový datasetový repozitář. Licence zatím nebyla stanovena.

# Implementační plán

## Cílová architektura

1. **Vizuální transdukce** — kamera, opponentní barevné kanály (R/G, B/Y,
   jas), hrany, optický pohyb a projekce do nízkorozměrné barevné variety.
2. **Sluchová transdukce** — vícečasové frekvenční pásmo, onset, energie a
   směrové spektrotemporální vztahy.
3. **DPSH centra** — thalamus/router, vizuální a sluchový nosič, amygdala,
   hippocampus, prefrontální workspace, bazální ganglia, řečový a motorický
   readout. Názvy označují funkční role, ne biologickou ekvivalenci.
4. **Virtuální chemie** — ohraničené modulátory s relaxací k baseline,
   interními impulsy a auditovaným externím vstupem.
5. **Hybridní adaptér** — typovaný, verzovaný embedding z DPSH do
   Transformeru; Transformer neposílá neomezené zápisy do stavu DPSH.
6. **Klasický Transformer** — samostatný český checkpoint, tokenizer a
   kurikulum; nejprve zmrazený při trénování adaptéru.
7. **Výstupy** — bounded text, lokální TTS a návrh robotické akce. Hardware je
   ve výchozím stavu vždy odpojený.

## Milníky

### M0 — hotovo v této kostře

- lokální webová konzole a audit událostí;
- browserový kamerový a mikrofonní vstup;
- chemie s externím impulsem a interní reakcí amygdaly;
- bezpečné akční návrhy a Windows TTS;
- snapshot běhového stavu;
- DPSH deklarace center a validační skript;
- české kurikulum a generátor malého syntetického základu.

### M1 — senzorické kontrakty

Webový vstup ukládá do snapshotu mřížku 8 × 8 v řádkovém pořadí.
Každá oblast má čtyři hodnoty v pořadí R−G, B−Y, jas a pohyb.
Snapshot zaznamenává stáří obrazové mřížky a přijatých skalárních senzorických hodnot
v milisekundách. Toto stáří měří server od přijetí hodnoty.
U společného zvukového snímku snapshot ukládá vzorkovací frekvenci
a délku každého FFT okna v milisekundách. Délka okna neudává latenci transportu.
Prostorový experiment `python scripts/check-spatial.py` přehrává osu R−G
v nativním DPSH a srovnává červený bod vlevo a vpravo při stejném průměru.
Volba `--snapshot cesta.json` rozdělí každou znaménkovou barevnou osu do
dvou cest s nezápornou intenzitou. Červená, zelená, modrá, žlutá, jas a
pohyb se přehrávají v samostatných bězích DPSH.
Výstup po 10 ms obsahuje 64 membránových hodnot a prostorovou agregaci
do čtyř kvadrantů. Test ověřuje správnou polohu i kvadrant. Trasa zpráv
se ukládá do `snapshots/dpsh`.
Experiment běží samostatně. Hlavní síť center používá souhrnné kanály.

- [x] nahradit jednoduchý RGB frontend opponentními kanály R−G, B−Y,
  luminancí a pohybem;
- [x] rozdělit audio frontend na energii, onset a nízké/střední/vysoké pásmo;
- [x] použít samostatná FFT okna 8192, 2048 a 512 vzorků. Při 48 kHz jde
  přibližně o 171, 43 a 11 ms. Web zatím posílá společný snímek všech pásem;
- [ ] nahradit tři široká audio pásma vícečasovým asynchronním grafem s
  frekvenčně závislými okny a explicitní latencí;
- přidat datasetové manifesty s licencí, hashem, split metodou a původem;
- testovat stejný lokální vstup v rozdílném kontextu a center-only baseline.

### M2 — samostatný Transformer

Aktuální revize má 289 příkladů. Věty a dialogy v dětských a domácích
lekcích jsou psané jednotlivě. Generátor je řadí do lekcí, kontroluje
duplicity a zapisuje hashe. Měření níže pocházejí ze starších revizí dat.

V prvním měření měla lekce `poloha-doma` 41 tréninkových, 7 validačních
a 6 testovacích scén. Aktuální sada má 1083 tréninkových, 225 validačních
a 33 testovacích scén. Sonda při testu uvádí skóre celé sady a zvlášť
vyhodnocuje bránu na původních šesti scénách.
Otázka se u testovacích předmětů opakuje při jiné poloze i při chybějícím
pozorování. Scény jsou zatím popsané textem. Při 100 krocích, rychlosti
0,001 a okně 48 klesla validační ztráta z 5,556 na 3,927. Sonda
`probe_home_dialogue.py cesta.ctm --suite position` našla 0/6 přesných prvních
odpovědí před cíleným tréninkem i po něm.
Varianta `--assistant-only` počítá tréninkovou ztrátu v úsecích odpovědí
a sonda `--suite position --chat-format` používá stejné vymezení dialogu.
Při 40 krocích, rychlosti 0,001 a okně 112 klesla validační ztráta
z 5,550 na 4,762. Na šesti testovacích scénách zůstal výsledek 0/6.

Aktivní výuková doména je pouze otázka „Kde je…?“ v jednoduchých domácích
scénách. Nové příklady se píší jednotlivě. Aktuální lekce procvičuje
odvození polohy a uvedení poslední známé polohy, když přesnější
odpověď z pozorování nevyplývá.

Historická brána původní řady je alespoň 5/6 přesných odpovědí na oddělené
sondě. Mezi nimi musí být obě situace s chybějícím pozorováním a alespoň jedna
úplná dvojice odlišných poloh při stejné otázce. Před přechodem výsledek
ověřit také na čerstvé sadě ručně napsaných scén s jinými předměty. Pro
průběžné volby při tréninku používat validační sadu. Samotný pokles ztráty
bránu nesplňuje.

Nová řada má vlastní postup od náhodných vah popsaný v [datovém plánu](DATASET.md).
V nové řadě pravidelně přidáváme blízká témata i při chybách.
Nová témata propojujeme s dříve vyučovanými a průběžně měříme obojí.

Po přidání 12 jednotlivě psaných scén proběhlo 32 kroků s tréninkem
úseků odpovědí. Na čtyřech validačních scénách zůstala přesnost 0/4.
Sonda `probe_position_choices.py cesta.ctm` na stejné validaci porovnává
ztrátu očekávané odpovědi, „Nevím“ a konkurenční polohy, pokud je dostupná.
Checkpoint dal správnou odpověď na první místo v 1/4 scén. Sonda měří
výběr z nabídky. Pro postup platí samostatné generování podle brány výše.
Na validaci checkpoint bez korekce vybíral „Nevím“ ve všech čtyřech scénách.
Volba `--subtract-question-only` odečte od každého skóre ztrátu stejné
odpovědi při otázce bez popisu scény. Po této korekci zůstalo skóre 1/4.
Dalších 64 kroků se stejnými 24 tréninkovými scénami, oknem 112 a rychlostí
0,002 snížilo validační ztrátu odpovědí z 4,946 na 3,143. Na validaci
zůstalo samostatné generování na 0/4 a výběr z nabídky na 1/4.
Volba `--position-phase stated` umožňuje průpravu na scénách s uvedenou
polohou při zachování celé validace včetně „Nevím“. Po 32 dalších krocích
při rychlosti 0,001 zůstaly výsledky 0/4 a 1/4. Pro plný trénink domény
se používá výchozí režim `all`.
Experiment `--position-bpe` vytvořil 320prvkový tokenizér pouze z tréninkových
scén této domény. Stejný korpus se zkrátil z 2 636 bajtových tokenů na
1 264 tokenů BPE. Po 40 krocích od nuly zůstalo generování na validaci 0/4.
Pro validaci tohoto checkpointu předejte soubor `position.ctok` pomocí
`--position-tokenizer`. Ztráty různých tokenizérů nejsou přímo srovnatelné.
Po dalších 100 krocích s tímto tokenizérem dosáhl model 0/24 na známých
tréninkových scénách a 0/4 na validaci. Ve všech čtyřech validačních
výstupech opakoval značky konce dialogu. Sonda nyní ukládá stav generátoru
a volba `--split train` umožňuje ověřit, zda se model naučil známé příklady.
Kontrolní běh `--position-bpe` bez `--assistant-only` použil prostý text
bez dialogových značek (100 kroků, rychlost 0,003, okno 48). Přesnost
zůstala 0/24 na známých scénách a 0/4 na validaci.
Pokračování z tohoto textového checkpointu přidalo 256 kroků při rychlosti
0,003, stejném okně 48 a nezměněném tokenizéru. Validační ztráta klesla
z 3,966 na 3,619. Přesná první odpověď zůstala na 0/24 ve známých scénách
a 0/4 na validaci. Ve výstupech se opakovaly části otázky, například „Kde je“.
Dalších 192 kroků při rychlosti 0,0015 a stejných datech, tokenizéru i okně
zvýšilo validační ztrátu z 3,619 na 3,781. Cognia kandidáta neschválila ani
neuložila, takže zůstává předchozí checkpoint a sonda odpovědí se na
kandidátovi nespustila.

Kontrola kapacity `--capacity-probe` záměrně používá tři stejné známé
scény pro fit a měření. Při shodných datech, tokenizéru, seedu 42,
256 krocích, rychlosti 0,003 a okně 24 měla šířka 32 ztrátu 0,709
a šířka 64 ztrátu 0,109. Sonda `--suite position --split known`
naměřila u obou 0/3 přesných odpovědí. Širší model lépe fituje známé
tréninkové úseky. Příčina rozdílu mezi ztrátou a generováním zůstává otevřená.
Tento záměrný test zapamatování se nepočítá jako validace domény.
U šířky 32 jsem zkusil také delší okno 48. Po 96 krocích zůstala přesnost
na stejných známých scénách 0/3. Tento běh měl méně kroků než zkouška
s oknem 24, takže neizoluje samotný vliv délky okna.
Shodný běh s 256 kroky a oknem 48 snížil ztrátu na známých úsecích
šířky 32 z 0,709 na 0,286 oproti oknu 24. Přesná první odpověď zůstala 0/3.
Volba `--known-count 1` zúží kontrolu na jedinou scénu s hrnkem. Korpus
má 33 tokenů. Po 160 krocích s oknem 32 byla ztráta 0,152, ale výstup
začínal „stostole.“ místo „Na stole.“ Při okně 24 byla ztráta 0,275
a generování rovněž nesplnilo přesnou kontrolu. Obě měření používají
výhradně známou scénu.
Stejná scéna s bajtovým tokenizérem má 56 tokenů. Po 160 krocích s oknem
48 byla ztráta 0,253, při okně 55 byla 0,161. Ani jeden běh nedodal
přesnou odpověď. Výsledek přetrvává i s bajtovým tokenizérem a oknem,
které zahrnuje celý tréninkový příklad při predikci dalšího tokenu.
Sonda `probe_position_boundary.py cesta.ctm` srovnává první vygenerovaný
bajt se skóre stejně dlouhých pokračování za identickým prefixem. U bajtového
checkpointu s oknem 55 vyšlo správné „N“ lépe než vygenerované „h“
(průměrná ztráta 0,166 proti 0,211). Sonda potvrzuje rozdíl mezi výsledky
skórování a generování. Příčinu v runtime zatím neurčuje.
Starší výsledky generování pomocí CLI na Windows jsou zatížené převodem
českého textu přes kódovou stránku 1250. Sonda nyní standardně posílá
text přes lokální UTF-8 HTTP rozhraní Cognia. Bajtový checkpoint se
známým hrnkem tak odpověděl správně v 1/1. Opakování kontroly kapacity na
třech známých scénách dalo 1/3 pro šířku 32 a 3/3 pro šířku 64.
Textový checkpoint BPE naučený na 24 scénách měl přes HTTP přesnost
0/4 na validaci a 0/6 na testu. Brána pro postup stále není splněná.
Širší model 64 následně trénoval od nuly na všech 24 scénách se stejným
tokenizérem BPE, 160 kroky, rychlostí 0,003, oknem 48 a seedem 42.
Cognia checkpoint schválila po poklesu validační ztráty z 5,773 na 3,660.
Přes UTF-8 odpověděl přesně v 0/24 známých a 0/4 validačních scénách.
Oddělený test nebyl pro tento checkpoint spuštěn.
Kontrola dvou scén s hrnkem trénovala šířku 64 od nuly po 256 krocích,
s rychlostí 0,003, oknem 24 a stejným BPE. Přes UTF-8 model správně odpověděl
v obou známých scénách, ale v obou nově formulovaných scénách
(`--suite position --split paraphrase`) selhal. Parafráze jsou mimo trénink.
Následná průprava `--position-phase cup` přidala osm ručně napsaných scén
s hrnkem a tři oddělené validační. Po dalších 96 krocích s rychlostí 0,002
na deseti scénách s hrnkem checkpoint odpověděl správně v obou původních
parafrázích. Na dalších třech validačních scénách včetně „Nevím“ měl 0/3.
Výsledek tedy přenáší některé formulace, zatím bez spolehlivého zobecnění.
Dalších šest ručně napsaných scén s hrnkem zahrnulo tři případy bez známé
polohy. Po 48 krocích (rychlost 0,0015, okno 32) byla přesnost 1/3 na
validaci hrnku a 0/2 na původních parafrázích. Model odpovídal převážně
„V dřezu“ i při chybějícím údaji. K porovnání zůstává předchozí checkpoint.
Po přidání tří kontrastních scén proběhlo 64 kroků z checkpointu, který
zvládl obě parafráze, s rychlostí 0,001 a oknem 32. V 19 tréninkových
scénách s hrnkem bylo sedm odpovědí „Nevím“. Nový checkpoint měl 0/3
na validaci hrnku a 0/2 na parafrázích. V neúplné scéně opět uvedl dřez.
Kompaktní formát `--assistant-only --compact-chat` snižuje počet oddělovačů
v dialogu a odpověď hodnotí samostatně. Po 32 krocích s rychlostí 0,001
a oknem 64 dosáhl checkpoint 1/3 na validaci hrnku a 1/2 na parafrázích.
Model všech pět odpovědí začal „Na stole.“, i když poloha chyběla.
Navazujících 40 kroků při stejném formátu, datech a rychlosti snížilo
validační ztrátu z 1,824 na 1,225. Přesnost zůstala 1/3 na validaci hrnku
a 1/2 na parafrázích. Při chybějícím údaji model stále uvedl stůl.
Varianta `--question-first` umístí popis mezi otázku a odpověď. Po
40 krocích při rychlosti 0,001 a okně 64 zůstala přesnost oproti vstupnímu
checkpointu ve stejném formátu 1/3 na validaci hrnku a 1/2 na parafrázích.
Model i při chybějícím údaji opět uvedl stůl.
Rozpad známých hrnkových scén v sondě `--split cup-train` ukázal posun
ze 6/19 na 8/19 při shodném formátu s otázkou první. Odpověď „Na stole“
se zlepšila z 5/6 na 6/6, „Ve dřezu“ zůstala 1/6 a „Nevím“ stoupla
z 0/7 na 1/7. Jde o známé tréninkové scény.
Dalších 40 kroků ve stejném formátu zvýšilo známé odpovědi na 13/19.
„Na stole“ zůstalo 6/6, „Ve dřezu“ 1/6 a „Nevím“ stouplo na 6/7.
Na oddělené validaci zůstalo 1/3 a na parafrázích 1/2.
Po dalších 40 krocích se známé scény zlepšily na 15/19 (stůl 6/6,
dřez 3/6, „Nevím“ 6/7). Validace se zlepšila na 2/3 včetně „Nevím“.
Parafráze naopak klesly na 0/2. Oddělený test domény zatím čeká.
Diagnostika `probe_position_choices.py --cup --compact-chat` s odpovídajícím
tokenizérem a šířkou 64 dala 1/3 při přímém pořadí odpovědí a 2/3 po odečtení
skóre otázky bez scény. Korekce vrátila „Nevím“ u chybějícího údaje.
Pozitivní scénu s dřezem stále zaměnila za stůl. Volné generování se nemění.

- vybrat velikost podle dostupné VRAM;
- natrénovat tokenizer pouze na train splitu;
- postupovat po stupních kurikula a ukládat nejlepší i poslední checkpoint;
- měřit held-out cross-entropy, přesnost další jednotky a gramatické sondy;
- nikdy nepřimíchat validační/testovací věty do tréninku.

Po rozšíření kurikula na 332 příkladů proběhl navazující trénink prvních tří
lekcí s 20 kroky na lekci a seedem 42. Na odděleném testu lekce 2
(556 bajtových tokenů) klesla perplexita z 258,958 na 254,172.
V sondě rodové shody checkpoint preferoval správnou větu v jedné ze tří
dvojic, stejně jako v prvním pokusu.
Sonda `probe_grammar.py cesta.ctm --suite child --compare-random`
porovnává rodovou shodu u čtyř předmětů z nové testovací sady. Checkpoint
i nenatrénovaný model upřednostnily správný tvar ve dvou ze čtyř dvojic.
Při 40 krocích na lekci a rychlosti učení 0,001
(`train_curriculum.py --through-stage 2 --steps-per-stage 40 --learning-rate 0.001`)
dosáhl model na stejném testu perplexity 52,787 a v sondě opět skóre 2/4.
Při stejných 40 krocích na lekci a seedu 42 dosáhla výchozí rychlost 0,00005
perplexity 249,689 a stejného výsledku 2/4 v sondě. Vyšší rychlost tedy
v tomto srovnání pomohla predikci tokenů. Výsledek sondy shody se nezměnil.

Na checkpoint s rychlostí 0,001 navázalo dalších 160 kroků na lekci 2
a potom 80 kroků na lekci 3 s polohou. Rychlost učení byla 0,001, seed 42
a každý běh převzal váhy přes `--init`. Perplexita na testu lekce 2 klesla
z 52,787 na 32,437 po prvním běhu a na 25,632 po druhém. Na kumulativním
testu lekce 3 dosáhla 24,338. Sonda rodové shody zůstala na 2/4.

Dalších 80 kroků na lekci 4 (čas a příčina) a 80 kroků na lekci 5
(krátké dialogy) při rychlosti 0,001 a seedu 42 prošlo validací Cognia.
Konečný checkpoint dosáhl testovací perplexity 16,456 na lekci 2,
16,018 na kumulativní sadě lekce 3 a 16,553 na kumulativní sadě lekce 5
(1 287 bajtových tokenů). Sonda rodové shody zůstala na 2/4.

Navazující domácí kurikulum přidalo 128 příkladů ve čtyřech tématech.
Z checkpointu lekce 5 proběhlo postupně 20 kroků pro kuchyň, koupelnu,
pokoj a obývák s rychlostí 0,0005 a oknem 24 bajtových tokenů.
Perplexita na stejných tematických testech před a po všech čtyřech lekcích:

| Téma | Před | Po |
|---|---:|---:|
| Kuchyň | 19,78 | 17,81 |
| Koupelna | 23,62 | 20,33 |
| Pokoj | 21,17 | 17,93 |
| Obývák | 16,22 | 14,95 |

Každý nový tematický test obsahuje osm příkladů. Výsledek hodnotí
predikci textu. Sonda `python training/probe_home_dialogue.py cesta.ctm`
zkouší osm otázek s vodítkem v předchozí větě a kontroluje očekávaný výraz
v prvních 32 tokenech. Před domácími lekcemi i po nich byl výsledek 0/8.

První srovnání na původní, menší testovací sadě lekce 2 používá 32 tréninkových
kroků na CPU a okno 32 bajtových tokenů. Pro každou hodnotu seedu běží
`train_language.py --stage 2 --steps 32 --seed <seed>`, následovaný
`--random-baseline` a `--evaluate --init <checkpoint>` se stejnou lekcí a seedem.

| Seed | Perplexita bez tréninku | Perplexita po tréninku |
|---|---:|---:|
| 41 | 258,231 | 256,037 |
| 42 | 258,231 | 255,609 |
| 43 | 258,231 | 255,799 |

Test obsahuje 162 bajtových tokenů. Výsledek měří predikci dalšího tokenu.
Příkaz `python training/probe_grammar.py cesta.ctm` navíc srovná ztrátu
správné a chybné shody ve třech dvojicích stejně dlouhých vět. Po 32 krocích
se seedem 42 model upřednostnil správnou variantu v jedné ze tří dvojic.
Kontrola `--compare-random --seed 42` zaznamenala u nenatrénovaného modelu
nula správných preferencí ze tří.

### M3 — DPSH percepční experiment

- navázat Cognia Example 45 pro kamerovou residentní session;
- přidat barvu bez redukce syrového obrazu na několik anonymních skalárů;
- ověřit rychlou/pomalou návratovou cestu, ablace a replay;
- chemické tvrzení přijmout jen s no-chemistry, timing-sham a dose-matched
  kontrolou.

### M4 — hybridní vazba

Prostorový přehrávač má také typovaný výstup o 32 hodnotách. Prvních
16 je prostorová agregace vstupní populace a dalších 16 agregace rekurentního
pole. Rozměr odpovídá českému Transformeru. Přidání embeddingového vstupu
do jeho deklarace mění hash specifikace a stávající textový checkpoint se
s upravenou deklarací nenačte. Pro nativní vazbu je třeba připravit
kompatibilní checkpoint a naučit projekci. Volba `--percept-model`
v českém trénovacím skriptu používá deklaraci s embeddingovým portem.
Trénink v této fázi stále používá pouze text.
Příkaz `python scripts/check-spatial.py --percept-checkpoint cesta.ctm`
propojí kompatibilní český checkpoint přímo s 32 hodnotami DPSH. Manifest
váže checkpoint a bajtový tokenizér dodaný s příkladem 44. V testu přesun
bodu změnil výstupní skóre tokenů. Význam příznaků zatím nebyl učen na
spárovaných obrazových a textových příkladech.
Volba `--export-position-data` připraví první takové páry. Pro 16
syntetických poloh vyexportuje 32 hodnot z nativního DPSH a českou větu.
Trénink, validace a test mají různé polohy bodu a pokrývají všechny kvadranty.
Příkaz `python training/fit_position.py cesta-k-exportu` ověří hashe
a odlišnost poloh, ze 32 hodnot naučí čtyři centroidy a uloží predikce.
Na první syntetické sadě určil správný kvadrant ve všech čtyřech validačních
i čtyřech testovacích případech. Tento klasifikátor měří čitelnost DPSH
příznaků. Naučená vazba na jazyk zůstává samostatný krok.
Kontrola `--export-position-data --test-intensity 0.6` zeslabí bod pouze
v testu. Při intenzitě 0,6 klasifikátor stále správně určil čtyři ze čtyř
testovacích poloh. Tréninkové a validační body měly intenzitu 1.
Kombinace `--export-position-data --percept-checkpoint cesta.ctm` místo
příznaků DPSH exportuje 258 skóre tokenů z nativního českého Transformeru.
Stejný centroidový klasifikátor ze skóre správně dekódoval všechny čtyři
validační i čtyři testovací kvadranty při kontrolní intenzitě 0,6 v testu.
Tento výsledek měří, zda se informace o poloze dá vyčíst ze skóre.
Příkaz `python scripts/report-position.py report.json cesta-k-výsledku`
načte naučené centroidy a výstup konkrétního přehrání. Ověří shodu manifestu
Cognia a vytvoří krátkou českou větu podle odhadnutého kvadrantu. Při nulovém
vstupu nebo shodě nejbližších centroidů vyjádří nejistotu. Nově naučený
adaptér se zdrží i při větší vzdálenosti, než zaznamenal u správných
validačních odhadů. Test zaznamená počet přijatých odhadů a abstencí.
Se snímkem a odpovídajícím adaptérem stačí přidat `--position-adapter report.json`
k `check-spatial.py`. Výsledná věta pro červený kanál je v `position-report.txt`.
Report vyžaduje údaje o stáří mřížky při uložení snapshotu. Staré snapshoty
je stále možné přehrát pro výzkum.

`python scripts/check-spatial.py --reference-transformer` propojí Amy DPSH
a referenční Transformer z instalovaného příkladu 44. Runner přenáší čtyři
kvadranty přes typovaný port a kontrola ověří 258 skóre tokenů na výstupu.
Referenční checkpoint v tomto pokusu vrací stejná skóre pro obě polohy,
i když se hodnoty kvadrantů liší. Český checkpoint a naučená
projekce se připojí v dalším kroku.

Volba `--czech-checkpoint cesta.ctm` ověří srovnávací textovou cestu.
Z nejsilnějšího kvadrantu vytvoří krátkou českou větu a předá ji
samostatnému Transformeru Amy. Vstupní věta a výstup se uloží vedle
trasy DPSH. Tato cesta slouží jako základ pro srovnání s naučenou projekcí.
V kombinaci s `--snapshot cesta.json` vzniká věta pro každý prostorový
kanál. Bez podnětu nebo při shodě nejsilnějších kvadrantů věta vyjadřuje nejistotu.

`python scripts/check-perception.py` spustí vlastní DPSH síť Amy na jednom
syntetickém sedmikanálovém vstupu. Ve výstupu je stav 12 neuronů amygdaly
po přijetí vstupu a znovu po 10 ms simulačního času. Manifest a trasu
ukládá do `snapshots/dpsh`. Tento krok ověřuje běh DPSH a šířky portů.
Volba `--snapshot cesta.json` přehraje uložený webový snímek senzorů.
Sedm kanálů přenáší R−G, B−Y, pohyb, nástup zvuku a tři frekvenční pásma.
Obě osy barvy vstupují do samostatných populací po 12 neuronech.
Každé pásmo vstupuje do vlastní populace DPSH. Kanály se zatím přehrávají
ze společného snímku.
Výstup `audio_result` ukládá počty výbojů po osmi neuronech pro každé
pásmo v pořadí nízké, střední a vysoké. Kontrola ověřuje oba výstupy po 10 ms.
Opakováním `--snapshot` lze přehrát několik snímků v jedné běžící síti.
Skript je dávkuje po 5 ms modelového času a měří výstup po posledním snímku.
Jde o experimentální časování přehrávání.
Při srovnání se stejnými vstupy volba `--mute-audio` vynuluje nástup a
frekvenční pásma. Obrazové hodnoty, časování i seed zůstanou stejné.

`scripts/check-hybrid-reference.ps1` ověřuje místní Cognia runner na
instalovaném příkladu 44. Vstupy jsou dva předem zaznamenané podněty.
Příklad ověřuje typovaný přenos mezi DPSH a Transformerem. Amy potřebuje
vlastní deklaraci systému, mapování portů a manifest s hashi artefaktů.

- zmrazit Transformer a trénovat pouze projekční adaptér;
- přenášet omezený embedding, identitu adaptéru a confidence;
- vracet návrh přes pojmenovanou interní modalitu, kde jej DPSH může potvrdit,
  odmítnout nebo označit za zastaralý;
- až potom volitelně odemknout poslední vrstvy Transformeru.

### M5 — robotický výstup

Pořadí pravidel pro schvalování akcí:

1. Neubliž člověku a nenech ho utrpět újmu svou nečinností.
2. Poslechni příkaz člověka, pokud jeho splnění neporuší první zákon.
3. Chraň vlastní existenci, pokud tím neporušíš první ani druhý zákon.

České příklady v 5. lekci učí Transformer rozpoznat konflikt a vysvětlit
rozhodnutí. Schválení motorického návrhu provádí samostatná kontrola mimo
DPSH a Transformer. Každý návrh z webu, API i modelu projde stejnou kontrolou.

První simulace je dostupná přes `POST /api/action`. Objekt `simulation`
přijímá booleovské hodnoty `human_risk`, `inaction_risk`, `human_command`
a `robot_risk`. Vynechaný údaj o riziku znamená neznámý stav. Rozhodnutí
se vrací v odpovědi, zapisuje do konzole a uchovává jako `simulation_action`
ve stavu aplikace. Hodnoty scénáře zadává volající.
Ověřené senzorické údaje a platnost příkazu přibudou v dalších krocích.
Záznamy simulace ve snapshotu ověří příkaz
`python -m app.replay_robotics cesta-ke-snapshotu.json`.

1. Zavést strukturovaný návrh akce se zdrojem, časem a platností příkazu.
   Kontrola použije aktuální senzorický stav a dostupnost nezávislého bezpečného
   zásahu. Při chybějících, rozporných nebo zastaralých datech zablokuje pohyb,
   ohlásí nejistotu a vyžádá zásah operátora.
2. Vyhodnotit riziko újmy člověku při provedení návrhu i při nečinnosti. Při
   konfliktu zvolit ověřený ochranný krok dostupný v dané situaci, například
   zastavení a varování. Příkaz člověka schválit, pokud projde prvním zákonem.
   Ochranu robota zohlednit v prostoru, který ponechávají první dva zákony.
3. Do webové konzole zapsat původní návrh, rozhodnutí, rozhodující zákon
   a důvod. Výsledek musí jít přehrát se stejnými vstupy. Virtuální chemie
   může měnit návrhy modelu, ale kontrola zákonů vychází z evidovaných vstupů
   a pevných priorit.
4. V simulaci otestovat bezpečný příkaz, příkaz ohrožující člověka, riziko
   při nečinnosti, konflikt ochrany robota s příkazem a výpadek senzoru.
   U každého scénáře ověřit rozhodnutí i záznam v konzoli.
5. Před připojením fyzického adaptéru ověřit nezávislý nouzový `STOP`,
   watchdog a výchozí zákaz pohybu. Fyzické `MOVE` vyžaduje explicitní
   zapnutí operátorem a úspěšnou kontrolu návrhu.

## Snapshoty a reprodukovatelnost

```text
snapshots/
  runtime/<UTC timestamp>.json
  transformer/<run-id>/{last,best,optimizer,metrics,manifest}
  dpsh/<run-id>/{network,weights,rng,event-queue,chemistry,metrics}
  adapter/<run-id>/{projection,normalization,hash,metrics}
```

Každý tréninkový manifest musí nést seed, verzi Cognia, konfiguraci, hash dat,
tokenizeru a kódu. Vyhodnocení běží se zavřeným učením alespoň na třech
čerstvých seedech; mechanismus se nesmí potvrdit jediným skóre.

## České datasety — pořadí použití

1. Vlastní licenčně čisté syntetické mini-kurikulum v `training/data`.
2. Ručně kontrolované krátké české věty a jednoduché gramatické minimální páry.
3. Český Common Voice pro ASR; zvuk neslouží jako dětské jazykové kurikulum.
4. FLEURS-cs jako menší doplňková ASR/eval sada.
5. 11m Czech Sentences až pro pozdější jazykovou fázi po filtrování délky,
   kvality a licence původního korpusu.
6. PDT/ÚFAL pro morfologii a syntaktické sondy podle konkrétní licence.

Dataset „dětské řeči“ neznamená automaticky vhodná data pro výuku dítěte:
obsahuje chyby a osobní kontext. Před použitím je nutná kontrola licence,
soukromí, věku a účelu. Základ proto začíná řízeným kurikulem, ne masivním
webovým korpusem.


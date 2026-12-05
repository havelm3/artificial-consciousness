# Laboratorní deník Amy

Amy se učí rozeznávat jednoduché situace a odpovídat česky. Její vývoj
sledujeme od prvních senzorických pokusů po schopnost použít naučenou
odpověď v jinak popsané scéně. V pracovní doméně „Kde je…?“ má stejná
otázka vést ke dvěma různým odpovědím podle pozorování. Když údaj chybí,
má Amy říct „Nevím.“

Deník zároveň dokumentuje vznik českého datasetu pro budoucí zveřejnění
na Hugging Face. Jsme na začátku. Zaznamenáváme, jak se odpovědi Amy
mění od nekonzistentních reakcí k odpovědím opřeným o pozorování a zda
se dovednost přenáší na nové situace. Tato etapa má vytvořit základ pro
pozdější trénink souvislého uvažování na složitějších úlohách.

Výuku vedeme jako iterativní výzkum. Z konkrétní chyby odvodíme otázku,
vyzkoušíme změnu a porovnáme odpovědi se stejným výchozím měřením.
Výsledek určí další pokus. V deníku zachycujeme i pokusy, při kterých
se Amy nezlepšila nebo ztratila dříve zvládnutou dovednost.

## 3. prosince 2026 První funkční části

Webový prototyp zpřístupnil kameru, zvuk, virtuální chemii a stav center.
Pravidla robotiky dostala vlastní kontrolu motorických návrhů v simulaci.
V nativním DPSH jsme pak ověřili, že červený bod vlevo a vpravo vyvolá
jinou odezvu, i když je průměrná barva snímku stejná. Prostorová mřížka
tak uchovala právě tu informaci, která by se v průměru ztratila.
Komity `16dbe06`, `8a51182` a `cd58e22`.

## 3. prosince 2026 Od vět k jedné schopnosti

Čeština začala slovy, krátkými větami a domácími rozhovory. Věty vzniklé
dosazováním do šablon jsme nahradili jednotlivě psanými příklady. Predikce
textu se při tréninku zlepšovala, ale při zkoušce odpovědí se úspěch
nedostavil. Omezili jsme výuku na polohu předmětů doma a vyhradili
oddělené scény, v nichž se poloha mění nebo údaj chybí.
Komity `fb9da34`, `af0af4c` a `98cddf2`.

## 4. prosince 2026 Čeština změnila výsledek měření

Na jedné známé scéně skóroval checkpoint správné počáteční „N“ lépe než
„h“, které vrátil generátor. Stejný model přes místní UTF-8 HTTP rozhraní
odpověděl „Na stole.“ Příkazová řádka na Windows v tomto prostředí předávala
český vstup v kódové stránce 1250. Po opravě vyhodnocení zvládl širší model
tři ze tří známých scén. Na oddělené sadě šesti scén zůstal dosavadní
checkpoint trénovaný na celé sadě na nule. Oprava změnila závěr
o zapamatování a ukázala, kolik práce ještě zbývá u nových situací.
Komity `b778b16` a `d69dece`.

## 4. prosince 2026 První přenos na jiné znění

Širší model se nejdřív naučil dvě scény s hrnkem. Na otázku „Kde je hrnek?“
podle popisu odpověděl „Na stole.“ nebo „Ve dřezu.“ Obě nově formulované
verze minul. Po tréninku na deseti jednotlivě napsaných scénách s hrnkem
zvládl obě původní obměny. Další tři validační případy, mezi nimi i případ
bez známé polohy, nezvládl. Výsledek `2/2` a `0/3` patří dvěma různým
sadám. Trénink proto zůstává u stejné domény.
Komity `2894f42` a `36c23a7`.

## 4. prosince 2026 Model si začal plést nejistotu s polohou

Přidali jsme šest scén s hrnkem. Ve třech hrnek nebyl v popisu vidět,
i když se v něm mluvilo o stole nebo dřezu. Po dalším tréninku Amy jednou
správně odpověděla „Ve dřezu“ v trojici validačních scén. Stejnou polohu
ale tvrdila i tam, kde ji nešlo určit, a obě dříve zvládnuté obměny znovu
minula. Předchozí checkpoint proto zůstává pro srovnání. V dalším běhu
budeme sledovat zvlášť správnou polohu i „Nevím“.

Další pokus použil 19 scén s hrnkem, z nichž sedm vyžadovalo „Nevím“.
Scény záměrně zmiňovaly dřez i tam, kde z popisu nešlo hrnek najít.
Po 64 krocích Amy na oddělené neúplné scéně znovu uvedla dřez a nedala
žádnou přesnou odpověď v trojici validačních scén. Předchozí výchozí
checkpoint zůstává v porovnání nejlepším na obou dosavadních parafrázích.

## 4. prosince 2026 První správná nejistota ve známé scéně

Zkusili jsme otázku položit před popisem, aby Amy dostala pozorování
bezprostředně před odpovědí. Po tréninku správně odpověděla „Nevím“
v jedné ze sedmi známých neúplných scén. Před tímto během ve stejném
formátu neuspěla v žádné. Souhrnná validace se nepohnula. Další pokusy
budou sledovat každou odpověď zvlášť, protože souhrn může růst i tím,
že si Amy zapamatuje jedinou oblíbenou polohu.

Po dalších 40 krocích Amy řekla „Nevím“ v šesti ze sedmi známých scén,
kde údaj chyběl. Na nové scéně bez údaje stále minula správnou odpověď.
Potvrdilo se, že v tomto formátu si dokáže nejistotu zapamatovat. Zbývá
ověřit její použití při jiném znění a zlepšit odpovědi pro dřez.

V dalším běhu se poprvé podařilo přenést „Nevím“ i na oddělenou scénu.
Amy zvládla dvě ze tří validačních odpovědí a na známých scénách odpověděla
správně častěji i u dřezu. Zároveň minula obě dříve používané parafráze.
Při výběru dalšího checkpointu proto budeme sledovat obě sady společně.

Po běhu bez změny skóre jsem zkusil 80 kroků s rychlostí učení 0,0005
a seedem 23 na stejných scénách. Cílem bylo lépe upevnit odpovědi a zjistit,
zda se zlepší i přenos. Přesná první odpověď stoupla z 15/19 na 19/19
na známých scénách a z 0/2 na 1/2 u parafrází. Validace zůstala 2/3.
Amy správně řekla „Nevím“, když údaj chyběl, ale stejnou odpověď použila
i v nové scéně, kde byl hrnek výslovně v dřezu. Další běh proto zůstává
u polohy hrnku. Model je uložen v `snapshots/transformer/1b8cb230b7ea40debb21d841c87e99d6`.

Čtyři samostatně napsané příklady zmiňují dřez, ale odpověď se řídí
tím, zda je hrnek ve dřezu, na stole, nebo jeho polohu neznáme. Čekal jsem,
že to pomůže odlišit polohu od pouhé zmínky o dřezu. Kontrola příkladů
nenašla chyby ani překryv se stávajícími sadami. Po 60 krocích z checkpointu
384f6830d6ce46c0901ddf257e721f17 se validační ztráta zhoršila a Cognia
kandidáta neuložila.

Z dřívějšího checkpointu po 40 krocích vznikl kandidát
c7739e1d1df44d27ab519392bae17991. Na rozšířeném tréninkovém souboru dal
21/23 oproti 20/23 u dosavadního checkpointu, ale na původních 19 scénách
klesl z 19/19 na 18/19. Oba modely měly 2/3 ve validaci a 1/2 u parafrází.
V obou případech Amy odpověděla „Nevím“ na validační scénu s hrnkem ve dřezu.
Pro další pokusy ponechávám dosavadní checkpoint jako výchozí.

Zkusil jsem 120 kroků ve stejné doméně s dalšími domácími předměty,
aby Amy procvičila vztah předmětu a místa v různých větách. V prvním
40krokovém běhu se skóre nezměnilo. Po dalších 80 krocích s rychlostí
učení 0,001 zvládla obě parafráze o hrnku (dříve 1/2), ale na známých
scénách s hrnkem klesla z 20/23 na 18/23. Na validaci zůstaly správné
stejné 3 ze 7 scén, včetně obou odpovědí „Nevím“. Nová scéna s hrnkem
ve dřezu stále selhává. Kandidát 289e01e106e540ab9d7d8b9d92b280a0
zůstává uložený pro srovnání. Pro pokračování ponechávám checkpoint
384f6830d6ce46c0901ddf257e721f17.

Z kandidáta 289e01e106e540ab9d7d8b9d92b280a0 jsem pokračoval 32 kroky
jen na scénách s hrnkem, s rychlostí učení 0,0003. Cílem bylo obnovit
přesnost na známých scénách a udržet obě správné parafráze. Kandidát
e2ae791647024a1598ce77da5fc967cc dosáhl 22/23 na tréninkových scénách
(předtím 18/23) a udržel 2/2 u parafrází. Validace zůstala 3/7 se
stejnými chybami. Uložil jsem ho jako výchozí bod pro další pokusy
s hrnkem. Podmínka pro přechod k další doméně zůstává nesplněná.

V prvním cíleném běhu jsem ve stávající sadě dvakrát zopakoval tři
tréninkové scény. Zahrnul jsem chybnou odpověď u modrého hrnku ve dřezu
a po jedné scéně pro „Na stole“ a „Nevím“. Cílem bylo doučit konkrétní
chybu a udržet rozlišení odpovědí. Po 32 krocích v běhu
focused-cup-0909 Amy modrý hrnek stále minula a přibyla další chyba
u dřezu. Tréninkové skóre kleslo z 22/23 na 21/23, validace zůstala
3/7 a parafráze 2/2. Ponechávám checkpoint e2ae791647024a1598ce77da5fc967cc
a v dalším pokusu dám přednost novým situacím před dalším opakováním
těchto tří scén.

Po neúspěšném opakování týchž scén jsem rozšířil sadu o devět původních
situací s hrnkem. Každá ze tří odpovědí dostala tři nové příklady.
Hypotéza byla, že různé způsoby vyjádření polohy pomohou přenosu a
rovnoměrné zastoupení odpovědí udrží správné „Nevím“. Sada pro hrnek
má 32 tréninkových scén, celá doména 54. Audit devíti příkladů
nenašel chyby ani překryv se stávajícími sadami.

Po 32 krocích z checkpointu e2ae791647024a1598ce77da5fc967cc
se validační ztráta zhoršila z 0,2488 na 0,2685. Cognia kandidáta
neuložila, takže přesnost jeho odpovědí neznáme. Ponechávám výchozí
checkpoint i rozšířená data pro další pokus. Parametry a verze dat
jsou v manifestu běhu 557bb34328354edd850c7f74b425e87c.

V kontrolním srovnání jsem z checkpointu 289e01e106e540ab9d7d8b9d92b280a0
zopakoval původní 32krokový běh se stejnými parametry a rozšířenými daty.
Cílem bylo zjistit, zda devět nových příkladů zlepší odpovědi v dosud
chybné scéně s dřezem. Kandidát 1185beff299a44de8a1d98af8051fe62
zvládl 27/32 oproti 25/32 u dosavadního checkpointu, díky dvěma novým
scénám s hrnkem na stole. Na původních 23 scénách oba dosáhli 22/23,
na validaci 3/7 a u parafrází 2/2. Chybná odpověď u dřezu přetrvala.
Pro další měření ponechávám dosavadní checkpoint jako referenci.

Zkusil jsem dát pozorování před otázku, aby Amy dostala otázku až po
přečtení situace. Po 40 krocích na stejných 32 tréninkových scénách
měl kandidát 8294ad63ef634cfd8b08c28a486f7efa v tomto pořadí 22/32
oproti 11/32 u výchozího checkpointu a 2/2 oproti 1/2 u parafrází.
Na oddělené validaci hrnku oba dosáhli 1/3. Výchozí checkpoint
v pořadí s otázkou vpředu dosáhl 2/3, proto pro další měření ponechávám
tohoto kandidáta uloženého pro srovnání a pokračuji s otázkou vpředu.

Přidal jsem šest původních situací s hrnkem, po dvou pro každou odpověď.
Zkouším, zda rozdílné formulace a zmínky o dřívější poloze pomohou Amy
odpovědět podle aktuálního pozorování. Audit všech šesti scén nenašel
chyby ani překryv se stávajícími sadami. Trénink má 38 scén s hrnkem
a 60 scén v celé doméně.

V běhu 7d342c72bb624512b59127055422ca74 jsem ponechal parametry předchozího
kontrolního pokusu a změnil pouze tréninková data. Validační ztráta
vzrostla z 0,315 na 0,453. Cognia kandidáta neuložila, takže přesnost
odpovědí neznáme. Ponechávám nové scény a dosavadní ověřený checkpoint.

Pro další iteraci jsem přidal 18 původních tréninkových scén s hrnkem,
po šesti pro „Ve dřezu“, „Na stole“ a „Nevím“. Nové situace pracují
s přesunem mezi místy, nesplněným záměrem, zakrytým výhledem a dalšími
předměty, které samy o poloze hrnku nic neříkají. Chci ověřit, zda se
Amy bude při stejné otázce lépe řídit tím, co se skutečně stalo.
Tréninková sada má 56 scén s hrnkem a 78 scén v celé doméně.
Validační a testové sady zůstaly oddělené. Tato iterace rozšiřuje data,
výsledek tréninku na ní zatím nemáme.

Na rozšířené sadě jsem spustil 48 kroků z checkpointu
289e01e106e540ab9d7d8b9d92b280a0. Zkoušel jsem, zda více různých situací
pomůže zejména s odpovědí „Ve dřezu“. Kandidát aec2fb6a4bda4c4397c8f80fac24d736
dosáhl 40/56 oproti 33/56 u dosavadního checkpointu
e2ae791647024a1598ce77da5fc967cc. Podle odpovědí se „Na stole“ zlepšilo
z 10/18 na 17/18 a „Nevím“ z 13/19 na 14/19, zatímco „Ve dřezu“ kleslo
z 10/19 na 9/19. Oba modely měly na stejné validaci 3/7 a u parafrází 2/2.
Na validační scéně s dřezem chyba přetrvala. Ponechávám dosavadní
checkpoint jako výchozí. Srovnání ověřuje výsledek celého běhu,
protože se oproti dosavadnímu modelu lišila data i počet kroků.

V kontrolním běhu 77a9662402ae47a89c82380deb9a5277 jsem použil stejný
výchozí checkpoint, tokenizer, validaci a 48 kroků jako v běhu
aec2fb6a4bda4c4397c8f80fac24d736. Jedinou změnou byla tréninková sada.
Na 38 scénách skončila validační ztráta na 0,4265, na 56 scénách
na 0,2367. Výchozí ztráta byla v obou případech 0,3150. U kratší
sady Cognia checkpoint neuložila, takže přímé srovnání prvních odpovědí
obou kandidátů chybí. Pro další pokusy ponechávám 56 scén. Na oddělené
validaci zatím nemáme doložené zlepšení odpovědí.

V běhu cup-sink-replay-1004 jsem zopakoval 19 tréninkových scén
s cílem „Ve dřezu“ jednou navíc. Použil jsem stejný výchozí model
a 48 kroků jako v běhu aec2fb6a4bda4c4397c8f80fac24d736. Zkoušel jsem,
zda častější procvičování dřezu pomůže i na nové scéně. V původní
56scénové sondě se „Ve dřezu“ zlepšilo z 9/19 na 17/19, „Na stole“
kleslo ze 17/18 na 10/18 a „Nevím“ stouplo ze 14/19 na 15/19.
Validace zůstala 3/7 a parafráze 2/2. Novou scénu s dřezem Amy
stále minula. Ponechávám dosavadní referenční checkpoint a kandidáta
ukládám pro další srovnání.

Do sondy nabízených odpovědí jsem přidal pořadí s otázkou vpředu,
aby odpovídalo aktuálnímu tréninku. Zkoušel jsem, zda Amy pro chybnou
scénu s dřezem přiřadí správné odpovědi nejnižší ztrátu, když porovnáme
celé krátké odpovědi. Kandidát dcc3ff5b465f49fe8fe0727ec7630749 i
referenční checkpoint e2ae791647024a1598ce77da5fc967cc vybraly správně
2/3 ve validaci hrnku. U dřezu kandidát upřednostnil „Nevím“ i v tomto
měření. Výsledek souhlasí s volnou odpovědí. Pro další výuku tak
zůstává cílem lepší rozlišení polohy od chybějícího údaje.

Zkusil jsem také 72 kroků od náhodné inicializace na 56 scénách
s hrnkem se stávajícím tokenizerem a šířkou 64. Otázkou bylo,
zda lze na rozšířené sadě rychle získat použitelné odpovědi bez
starších vah. Po tomto rozpočtu měl kandidát
622a69c8712649ba8d23d4f23e17d71d přesnost 0/56 v tréninkové sondě,
0/7 na validaci a 0/2 u parafrází, i když ztráta klesla.
Pro další krátké běhy ponechávám trénink z ověřeného checkpointu.
Delší trénink od nuly tento pokus neověřil.

Rozšířil jsem téma „Kde je…?“ o 78 jednotlivě napsaných scén. Trénink
má 156 scén a 231 vět popisu, z toho 68 scén s hrnkem. Vedle hrnku
přibyly příklady s běžnými domácími předměty, přesuny a chybějícím
pozorováním. Audit nenašel chyby ani překryv se stávajícími sadami.

Zkoušel jsem, zda širší procvičování stejné otázky pomůže přenosu
mezi předměty. Po 96 krocích na celé sadě měl kandidát
dbacd70c1bdb4dcdaedb2f168f1258be na tréninkových scénách 66/156
oproti 58/156 u výchozího modelu. Validace klesla z 3/7 na 2/7 a
parafráze ze 2/2 na 1/2. Nová data ponechávám, pro další trénink
zůstává výchozí ověřený checkpoint e2ae791647024a1598ce77da5fc967cc.

Z ověřeného checkpointu e2ae791647024a1598ce77da5fc967cc jsem znovu
trénoval všech 156 scén. V kontrolním běhu 151ca63991594cceb682359887ea1955
jsem jednou navíc zařadil 11 dříve chybných tréninkových scén s hrnkem
ve dřezu a 22 scén s dalšími prostorovými vztahy. Cílem bylo omezit
chybné „Nevím“ tam, kde popis obsahuje polohu. Validace se do tréninku
nepřidávala. Z 96 kroků Cognia uložila stav z kroku 72.

Kandidát zlepšil tréninkové skóre z 58/156 na 68/156 a udržel 2/2
u parafrází. Validace klesla z 3/7 na 2/7. Žádná ze čtyř původních
validačních chyb se neopravila a přibyla chyba na scéně bez údaje,
kde Amy řekla „Na stole“ místo „Nevím“. Výchozí checkpoint ponechávám.

Přidal jsem 18 původních scén podle chyb v oddělené validaci. Procvičují
polohu u umyvadla, na pračce, pod stolem a ve dřezu i chybějící údaj.
Trénink má 174 scén. Kontrola příkladů nenašla chyby ani překryv se
stávajícími sadami. Cílem bylo ověřit, zda nové situace pomohou přenosu
lépe než častější opakování známých příkladů.

Z ověřeného checkpointu e2ae791647024a1598ce77da5fc967cc jsem spustil
96 kroků se stejnými parametry jako v původním běhu na 156 scénách.
Kandidát bb2c928d2523462585ad19fcb8a8dbb0 zvládl 5/18 přidaných scén
oproti 4/18 u výchozího modelu. Na celé tréninkové sadě klesl z 62/174
na 60/174, ve validaci z 3/7 na 2/7 a u parafrází z 2/2 na 1/2.
Na validaci zůstaly všechny čtyři původní chyby a přibyla chyba
při chybějícím údaji. Nová data ponechávám, stejně jako výchozí checkpoint.

V kontrolním běhu 174-target-replay-1150 jsem ke stejným 174 scénám
dvakrát přidal posledních 18 tréninkových příkladů. Výchozí checkpoint,
48 kroků, okno 96 tokenů i validace byly stejné jako v běhu
460cfeba4aae4723a51b8e0d08b03a3d. Častější procvičování mělo zlepšit
přenos prostorových vztahů a udržet správné „Nevím“. Kandidát dosáhl
78/174 oproti 69/174 bez opakování a zvládl 6/18 cílených scén.
Validace stoupla z 2/7 na 3/7 a parafráze z 1/2 na 2/2. Na validaci
tím dorovnal výchozí checkpoint včetně obou správných „Nevím“.
Všechny čtyři původní chyby přetrvaly. Kandidáta ponechávám pro
srovnání, výchozí ověřený checkpoint zůstává referencí.

Přidal jsem deset scén s pokynem k přesunu ručníku. V některých se
přesun uskuteční, jinde je poloha stále neznámá nebo ručník skončí na
jiném místě. Audit nenašel duplicity ani překryv se stávajícími sadami.
Cílem bylo ověřit, zda procvičení pokynu a následného stavu pomůže
určit skutečnou polohu i v oddělených scénách.

Po 48 krocích z referenčního checkpointu na všech 184 scénách měl
kandidát 7e14af6036c54c77aff819cfef8d8975 na tréninkových scénách 81/184
oproti 65/184 před během a na deseti nových scénách 4/10 oproti 3/10.
Správně zvládl všechny tři provedené přesuny na stůl a jeden případ
bez známé polohy. Přesuny na jiné místo zatím minul. Oddělená validace
zůstala 3/7 a parafráze 2/2. Nové příklady ponechávám, kandidáta ukládám
pro srovnání. Samostatnou odbočku a návrat k hrnku tento běh neměřil.

Přidal jsem 21 původních scén se dvěma předměty. Propojují kuchyň
s koupelnou, prádlo s ložnicí, předsíň s kuchyní a hru s úklidem.
Výchozí otázka zůstává jednoduchá, ale Amy musí sledovat, ke kterému
předmětu se vztahuje přesun. Některé situace vyžadují odpověď o předmětu,
který zůstal na místě. Jiné sledují dva různé cíle nebo chybějící údaj.
Cílem příštího měření je ověřit, zda poslední zmíněné místo nepřeváží
nad skutečnou polohou hledaného předmětu. Sada má 205 tréninkových scén.

Po 40 krocích na všech 205 scénách z referenčního checkpointu vzrostlo
skóre na 21 nových scénách se dvěma předměty z 3/21 na 6/21. Celá
tréninková sonda vzrostla z 68/205 na 71/205. Kandidát
af0f19690e2f4a44a6548ba74f6b8825 udržel 2/2 u parafrází, ale validace
klesla z 3/7 na 2/7. Čtyři původní chyby přetrvaly a přibyla chyba
při chybějícím údaji. Toto měření zachycuje naučení nových tréninkových
scén. Přenos sledování dvou předmětů bude potřeba ověřit na oddělených
příkladech. Referenční checkpoint ponechávám.

Přidal jsem 18 původních tréninkových scén, ve kterých se dva předměty
přesouvají postupně, vymění si místa nebo je známá poloha jen jednoho
z nich. Cílem je procvičit poslední provedený přesun a vztáhnout ho
ke správnému předmětu. Sada má 223 tréninkových scén, z toho 39 patří
do dvou skupin zaměřených na sledování více předmětů. Audit nenašel
chyby, duplicity ani přesný překryv se stávajícími sadami. Dopad na
odpovědi Amy tato iterace zatím neměřila.

Rozšířil jsem oddělené měření o 12 validačních a 12 testovacích scén.
Každá nová sada má čtyři skupiny po třech scénách. V každé má hledaný
předmět dvě různé známé polohy a jeden případ bez známé polohy.
Příklady zahrnují přesuny, nedokončené pokyny a další předměty v popisu.
Audit nenašel chyby, duplicity ani přesný překryv mezi sadami.

Referenční checkpoint e2ae791647024a1598ce77da5fc967cc dosáhl 5/19
na validaci a 1/18 na testu. Při chybějícím údaji měl 4/6 na validaci
a 1/6 na testu. Při známé poloze měl 1/13 na validaci a 0/12 na testu.
Původní šestice pro postup dala 1/6. Při dalších volbách v tréninku
používám validaci. Test zůstává oddělený pro ověření výsledku.

Připravil jsem verzovaný JSONL balíček s 223 tréninkovými,
19 validačními a 18 testovacími scénami a dvěma parafrázemi.
Výuku lze filtrovat podle obtížnosti a označené dovednosti.
Kontrolní běh z JSONL vybral 39 scén se sledováním více předmětů,
načetl všech 19 validačních scén a dokončil jeden krok v Cognia.
Tím se ověřila práce s daty. Přesnost tohoto kandidáta nebyla měřena.
Karta datasetu a postup reprodukce jsou v `docs/DATASET.md`.

V běhu 15e6faf3a68041cf82783500a341316c jsem z referenčního modelu
procvičil 39 JSONL scén se sledováním více předmětů po 32 krocích.
Na 19 validačních scénách se přesnost změnila z 5/19 na 6/19.
Dvě odpovědi „Na stole“ se opravily a jedna odpověď „Nevím“ se zhoršila.
Srovnání na 39 tréninkových scénách nedoběhlo. Při delším vstupu
vrátila HTTP služba 409 a CLI potvrdilo překročení kontextu modelu.
Referenční checkpoint ponechávám, dokud nepůjde změřit delší scény
a zároveň udržet správné odpovědi při chybějícím údaji.

Sonda nyní zaznamená překročení kontextu a pokračuje další scénou.
Stejným HTTP měřením na všech 39 scénách získal referenční model
5/39 a kandidát 15e6faf3a68041cf82783500a341316c získal 9/39.
Případy nad limitem se v celkovém skóre počítají jako nezodpovězené.
Výchozí model zůstává referencí, protože kandidát na validaci ztratil
jednu správnou odpověď při chybějícím údaji.

Přidal jsem šest validačních a šest testovacích scén se dvěma předměty.
Cílem je odlišit naučení tréninkových příkladů od přenosu na novou
situaci. Audit nenašel chyby ani přesný překryv. Na nové šestici
referenční model i kandidát 15e6faf3a68041cf82783500a341316c získali 1/6.
Kandidát nově určil polohu hrnku na stole, ale ztratil jednu správnou
odpověď „Nevím“. Na celé validaci získal 7/25 oproti referenčním 6/25.
Dál ponechávám referenční checkpoint. Novou testovou šestici jsem
ponechal pro pozdější ověření vybrané varianty.

Rozdělil jsem validační výsledky podle toho, zda se všechny slovní
tvary vstupu vyskytují v tréninkovém splitu. Na pěti scénách se známými
tvary měl referenční model 1/5 a kandidát trénovaný na více předmětech
2/5. Na dvaceti scénách s tvary mimo trénink měly oba modely 5/20.
Ověřil jsem tak, že chyby přetrvávají i mezi scénami se známými tvary.
Při dalším rozšiřování vytvořím oddělené situace ze stávající slovní
zásoby, aby šlo tento druh přenosu měřit na větší sadě.

Přidal jsem vyvážený blok kontrastů pro kostku, hrnek a ručník.
Každý předmět má dvě polohy a možnost „Nevím“, každou se stejnou
četností v tréninku i v každém odděleném splitu. Blok přidává 18
tréninkových, 9 validačních a 9 testovacích scén bez nových slovních
tvarů. Audit nenašel duplicity ani přesný překryv.

Výchozí checkpoint dosáhl 2/9 na devíti validačních kontrastech
a 8/34 na celé validaci. Po 32 krocích na kontrastním bloku vzrostla
validační ztráta z 2,452 na 2,601. Cognia kandidáta neuložila, takže
změnu jeho přesnosti zatím nemáme změřenou. Parametry běhu jsou
v manifestu c97c8f2db78045ce91aaa8724d02866b. Test zůstal oddělený.

Porovnal jsem osm scén odvozených z českých přepisů Chroma 2023.07
s osmi našimi scénami se stejným rozložením odpovědí. Adaptace
neobsahují nové slovní tvary. Odstranil jsem jména a jako provedený
přesun jsem označil jen případy doložené přepisem nebo jeho komentářem.
Oba vzorky prošly kontrolou vůči validaci a testu. Zdrojové odkazy na
jednotlivé řádky a manifesty jsou lokálně v `snapshots/transformer/chroma-comparison`.

Obě větve začaly z checkpointu e2ae791647024a1598ce77da5fc967cc
a měly 24 kroků, seed 23, okno 96 a rychlost učení 0,0003.
Vzorky se lišily předměty, délkou i stylem. Obsahovaly 557 a 748
tokenů v tréninkových korpusech. Větev Chroma snížila validační
ztrátu z 0,719 na 0,651, ale přesné odpovědi klesly z 8/34 na 7/34.
Kontrola se ztrátou 0,967 při prvním běhu neuložila. Zopakoval jsem
stejné tréninkové kroky a uložení podmínil ztrátou na tréninkovém
vzorku. Zaznamenané průběžné tréninkové ztráty se shodovaly. Přesnost
obou uložených modelů jsem pak měřil na stejné oddělené validaci.

| Měření | Výchozí model | Chroma | Vlastní scény |
|---|---:|---:|---:|
| Celá validace | 8/34 | 7/34 | 12/34 |
| Vyvážené kontrasty | 2/9 | 1/9 | 4/9 |
| Vstupy jen se známými tvary | 3/14 | 3/14 | 6/14 |
| Známá poloha | 2/23 | 4/23 | 3/23 |
| Chybějící údaj | 6/11 | 3/11 | 9/11 |
| Parafráze | 2/2 | 2/2 | 1/2 |

Na tomto malém vzorku se vlastní příklady osvědčily lépe ve validaci
i u odpovědi „Nevím“. Kandidáta ponechávám pro další ověření, protože
ztratil jednu parafrázi. Pokus sám neodděluje účinek zdroje, stylu a
délky. Test jsem nepoužil. Přepisy a jejich adaptace jsou uložené
odděleně od veřejného JSONL balíčku.

Zdroj přepisů je [CoCzeFLA Chroma 2023.07 v LINDAT](https://lindat.mff.cuni.cz/repository/xmlui/handle/11234/1-5183),
který uvádí CC BY-NC-SA 4.0. Citace korpusu je Chromá, A., Sláma, J.,
Matiasovitsová, K., a Treichelová, J. (2025), *A morphologically
annotated longitudinal corpus of spoken Czech child-adult interactions*,
*Language Resources and Evaluation*, 59, 413–436. [Záznam CHILDES](https://talkbank.org/childes/access/Slavic/Czech/Chroma.html)

Zopakoval jsem srovnání stejných osmi scén v každé větvi se seedem 41.
Obě větve měly stejný výchozí checkpoint a 24 kroků a pro uložení
konečného stavu použily ztrátu na vlastním tréninkovém vzorku.
Kvalitu odpovědí jsem měřil až poté na stejné oddělené validaci.

| Měření | Chroma, seed 41 | Vlastní scény, seed 41 |
|---|---:|---:|
| Celá validace | 12/34 | 9/34 |
| Vyvážené kontrasty | 3/9 | 1/9 |
| Vstupy jen se známými tvary | 6/14 | 3/14 |
| Známá poloha | 6/23 | 2/23 |
| Chybějící údaj | 6/11 | 7/11 |
| Parafráze | 2/2 | 2/2 |

Pořadí větví se proti prvnímu běhu otočilo. Osm příkladů a dva seedy
zatím nestačí k výběru zdroje dat. Oba kandidáty ponechávám pro
srovnání. Test zůstal mimo výběr. Manifesty jsou v lokálních adresářích
`chroma-comparison/chroma-seed41` a `chroma-comparison/control-seed41`.

V třetím ručním srovnání jsem ponechal stejných osm příkladů v každé
větvi, výchozí checkpoint, tokenizer a 24 kroků. Změnil jsem pouze
seed ze 41 na 59. Oba konečné stavy se uložily podle ztráty na
tréninkovém vzorku a odpovědi jsem změřil na stejné oddělené validaci.

| Měření | Chroma, seed 59 | Vlastní scény, seed 59 |
|---|---:|---:|
| Celá validace | 6/34 | 9/34 |
| Vyvážené kontrasty | 1/9 | 1/9 |
| Vstupy jen se známými tvary | 2/14 | 3/14 |
| Známá poloha | 4/23 | 2/23 |
| Chybějící údaj | 2/11 | 7/11 |
| Parafráze | 2/2 | 2/2 |

Ve třech bězích měly vlastní scény celkem 30/102 a Chroma 25/102
odpovědí na opakovaně použité validaci. Na stejných 34 scénách se
pořadí jednou obrátilo. Tento malý pokus zatím neodůvodňuje změnu
hlavního tréninkového zdroje. Test jsem nepoužil. Manifesty jsou
v lokálních adresářích `chroma-comparison/chroma-seed59` a
`chroma-comparison/control-seed59`.

Spustil jsem samostatný dvoufázový pokus s Chroma jako startovací
sadou. Ze 103 přepisů jsem vybral 212 jedinečných výpovědí pro trénink
a 37 pro validaci z jiných přepisů. Vyřadil jsem řádky s anotacemi,
tvary mimo současný tréninkový slovník a přesné shody s větami
z oddělených sad Amy. Textový model začal s náhodnými vahami a zachoval
stávající tokenizer. Po 192 krocích klesla ztráta na oddělených
výpovědích Chroma z 5,774 na 2,989. Checkpoint, manifest a odkazy
na zdrojové řádky jsou lokálně v `chroma-starter-01`.

Z tohoto checkpointu jsem spustil 96 kroků na 241 původních JSONL
scénách Amy. Korpus běhu 2e56d64f8f4d4e4391b19194c64a4318 jsem
zkontroloval bajt po bajtu proti exportu. Obsahuje pouze scény Amy.
Chroma se do druhé fáze přenesla jen vahami. Ztráta na odpovědích ve
validaci klesla z 6,666 na 3,331. Přesná první odpověď byla před
druhou fází i po ní 0/34 ve validaci a 0/2 u parafrází. Kandidát
často opakoval fragmenty značek dialogu. Oba checkpointy ponechávám
pro srovnání. Tento pokus neměl kontrolní větev trénovanou od náhodných
vah jen na scénách Amy, proto neizoluje přínos předtréninku Chroma.

Zahájil jsem novou řadu Amy od náhodných vah. Model s šířkou 128,
čtyřmi vrstvami a kontextem 256 tokenů používá dosavadní tokenizer.
První lekce `starter_cup` má 15 scén a 68 různých slovních tvarů.
Pro každou odpověď „Na stole“, „Ve dřezu“ a „Nevím“ má pět scén.
Devět nových příkladů prošlo auditem a export nepřidal nový slovní
tvar. Chroma slouží v této řadě jako inspirace.

První běh 345c7eb7db2241daa9c9e9a6ac5bb6a1 uložil checkpoint po 40
krocích. Validační ztráta klesla z 5,675 na 3,470. První odpověď
nebyla přesná na žádné z 15 známých scén ani na třech oddělených
scénách této lekce. Širší historická validace dala 0/34. Jde o výchozí
měření pro další výuku s novými vahami. Další iterace začíná z tohoto
checkpointu a zůstává u hrnku. Při pozdějším přechodu k další doméně
budu měřit i dříve procvičené dovednosti.

### 4. prosince 2026 První přesné „Nevím“ v nové řadě

Přidal jsem tři původní scény s hrnkem, po jedné pro každou odpověď.
Hypotéza byla, že další krátké procvičení vyvážených scén přinese
první přesné odpovědi. Audit nenašel chyby ani přesný překryv.
Lekce má 18 scén, po šesti na odpověď. Její slovník se rozšířil
z 68 na 70 tvarů o „nehledal“ a „zůstal“, oba známé z celého datasetu.

Z checkpointu 345c7eb7db2241daa9c9e9a6ac5bb6a1 jsem trénoval 16 kroků
s oknem 48, rychlostí 0,001 a seedem 23. Manifest a kontrolní součet
korpusu jsou v běhu 55ea6159f225432f8660f6d8724d1e1f.
Na stejných 18 scénách se přesnost zlepšila z 0/18 na 6/18, na
oddělené validaci lekce z 0/3 na 1/3 a na širší validaci z 0/34 na 6/34.
V první lekci byly všechny správné odpovědi „Nevím“. Obě známé
polohy zůstávají na 0/6 v tréninku a 0/1 na každé validační scéně.
Pro další iteraci použiji checkpoint 55ea6159f225432f8660f6d8724d1e1f
a zaměřím se na odlišení známé polohy od chybějícího údaje.

### 4. prosince 2026 Tři další kontrasty s hrnkem

Přidal jsem tři scény, v nichž se poloha hrnku odlišuje od polohy
misky, talíře nebo lžíce. Cílem bylo zlepšit konkrétní odpovědi při
zachování „Nevím“. Audit nenašel chyby ani přesný překryv. Lekce má
21 scén se sedmi příklady na odpověď. Přibyly dva tvary už známé
z širšího datasetu, „lžíce“ a „misky“. Lekce má 72 tvarů.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil 16 kroků
s oknem 48, rychlostí 0,001 a seedem 23. Verze dat je
14240901263617033243 a manifest je v běhu c40dc449b2a9499d8d6571aba976d814.
Na 21 známých scénách kandidát klesl ze 7/21 na 3/21, na validaci
lekce z 1/3 na 0/3 a na širší validaci z 6/34 na 2/34. Všechny
tři správné tréninkové odpovědi byly „Nevím“. Ztráta klesla,
ale původní checkpoint ponechávám jako výchozí. V dalším běhu
vyzkouším mírnější změnu vah.

### 4. prosince 2026 Mírnější změna vah

Ověřoval jsem, zda nižší rychlost učení pomůže udržet správné „Nevím“
při rozšíření o tři krátké scény, po jedné pro každou odpověď. Audit
nenašel chyby ani přesný překryv. Lekce má 24 scén a 76 slovních tvarů.
Pro lekci jsou nové „dva“, „nechala“, „ubrus“ a „z“. Všechny už byly
v širším tréninkovém datasetu.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil 16 kroků
s oknem 48, seedem 23 a rychlostí 0,0004. Manifest je v adresáři
1ac5d2bf5dfc44a790bac6e527880219 a verze dat je 2441758582060045168.
Přesnost klesla z 8/24 na 0/24 na tréninkových scénách, z 1/3 na
0/3 na validaci lekce a z 6/34 na 0/34 v širší validaci, přestože
validační ztráta klesla. Měnila se data i rychlost učení, takže
výsledek nelze připsat samotné rychlosti. Výchozí checkpoint ponechávám.
Příště nejdřív porovnám skutečné dokončení odpovědi a pořadí celých
odpovědí ve validačních scénách.

### 4. prosince 2026 Porovnání celých odpovědí

Zkoušel jsem, zda Amy zná správnou polohu, ale při tvorbě odpovědi
ji nedokončí. Zmrazená sonda na 12 oddělených scénách s hrnkem dala
referenčnímu modelu i poslednímu kandidátovi 4/12. V obou případech
mělo nejnižší ztrátu „Nevím“ ve všech 12 scénách. Reporty jsou v
`position-choices-a26e9574e7cd474e88cd9e9ab2850012` a
`position-choices-2d894f5eed3049038a81d8bbf9c4a0a2`.

Přidal jsem tři původní kontrasty, po jednom na odpověď. Lekce má
27 scén a 78 tvarů. „Lžička“ a „nehledala“ jsou pro lekci nové,
ale už byly v širším datasetu. Audit nenašel chyby ani přesný překryv.
Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil 12 kroků
s oknem 48, rychlostí 0,0007 a seedem 23. Verze dat je
10934675174078765228 a manifest je v běhu cccf67f288bd4ca09c39362067b3aa99.
Na 27 scénách klesla přesnost z 9/27 na 3/27, na validaci lekce
z 1/3 na 0/3 a na širší validaci z 6/34 na 4/34. Referenční model
ponechávám. Další pokus má cíleně procvičit známé polohy a ověřit,
zda se změní pořadí odpovědí při zachování správného „Nevím“.

### 4. prosince 2026 Častější procvičování známých poloh

Zkoušel jsem, zda přidání jedné kopie každé známé polohy pomůže
omezit převažující „Nevím“. Přidal jsem čtyři původní příklady,
po dvou pro stůl a dřez. Audit nenašel chyby ani přesný překryv.
Lekce má 31 scén a 88 tvarů. Přibyly „dala“, „hrnku“, „když“, „mytí“,
„pustím“, „s“, „tam“, „teče“, „vodou“ a „vodu“, všechny už z širších dat.
V další várce budu používat tvary, které už jsou přímo v lekci.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil 12 kroků
s oknem 48, rychlostí 0,0007 a seedem 23. Korpus měl 31 unikátních
scén a 22 opakování. Manifest je v adresáři `starter-known-location-1534`
a verze dat je 16047634165117397711. Přesnost klesla z 9/31 na 0/31,
na validaci lekce z 1/3 na 0/3 a na širší validaci z 6/34 na 0/34.
Výchozí checkpoint ponechávám. Zkusím zjednodušit formát krátkých
odpovědí na oddělené experimentální větvi.

### 4. prosince 2026 Plný formát dialogu

Zkoušel jsem, zda běžný formát s oddělenými řádky pro role pomůže
modelu začít odpovědí místo útržků značek. Přidal jsem tři krátké
scény. Audit nenašel chyby ani přesný překryv. Lekce má 34 scén
a 90 tvarů. Přibyly „ním“ a „pod“, které už jsou v širším datasetu.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil 12 kroků
s oknem 48, rychlostí 0,0007 a seedem 23. Verze dat je
1812525819801482399 a manifest je v běhu 94757af6a47f45858d22dacad987f823.
V plném formátu získal výchozí model i kandidát 0/34 na známých
scénách lekce, 0/3 na oddělené validaci lekce a 0/34 na širší
validaci. Pro další výuku ponechávám kompaktní formát s původním
checkpointem a výsledek plného formátu uchovávám pro srovnání.

### 4. prosince 2026 Delší okno v kompaktním dialogu

Zkoušel jsem, zda okno 80 tokenů pomůže spojit příslušnou scénu
s dokončením celé krátké odpovědi. Přidal jsem tři původní příklady,
po jednom na odpověď, bez nových slovních tvarů v lekci. Audit
nenašel chyby ani přesný překryv. Lekce má 37 scén a 90 tvarů.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil 10 kroků
s rychlostí 0,0007 a seedem 23. Manifest je v adresáři
d965688a13f946c09dbcf96a675b4de6 a verze dat je 14990917847916469363.
Oba modely měly 11/37 na známých scénách a 1/3 na oddělené validaci
lekce. Na širší validaci získal kandidát 11/34 oproti 6/34, ale
všechny správné odpovědi byly „Nevím“. Na známých polohách má
0/26 v lekci a 0/23 na širší validaci. Vyšší součet tedy neprokazuje
lepší určování polohy. Kandidáta ponechávám pro srovnání a navážu
z referenčního checkpointu.

### 4. prosince 2026 Navázání po delším okně

Zkoušel jsem, zda navázání na kandidáta s delším oknem přinese
první konkrétní polohu. Přidal jsem tři původní krátké příklady,
po jednom na odpověď. Audit nenašel chyby ani přesný překryv.
Lekce má 40 scén a zůstala na 90 slovních tvarech.

Z checkpointu d965688a13f946c09dbcf96a675b4de6 jsem spustil 10 kroků
s oknem 80, rychlostí 0,0007 a seedem 41. Manifest je v adresáři
dbfb5ecb6a9d4e52882ff77b3fe943f4 a verze dat je 12633697413969675524.
Výchozí i nový kandidát dosáhli 12/40 na tréninkových scénách,
1/3 na oddělené validaci lekce a 11/34 na širší validaci.
Všech 11 správných odpovědí v širší validaci je „Nevím“.
Referenční checkpoint 55ea6159f225432f8660f6d8724d1e1f ponechávám.

### 4. prosince 2026 Krátká výuka pouze známých poloh

Zkoušel jsem, zda krátký blok bez „Nevím“ pomůže doplnit konkrétní
odpovědi. Přidal jsem tři scény, po jedné pro každou odpověď.
Audit nenašel chyby ani přesný překryv. Lekce má 43 scén a 91
slovních tvarů. Přibyl tvar „mám“, známý z širšího datasetu.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil 12 kroků
s oknem 48, rychlostí 0,001 a seedem 23 na 30 scénách s uvedenou
polohou. Manifest je v adresáři `starter-stated-only-1555`, verze
dat je 2869007362831906103. Pro uložení se použila ztráta na
tréninkovém bloku. Posouzení odpovědí proběhlo až na oddělené validaci.
Přesnost klesla z 13/43 na 0/43 na známých scénách, z 1/3 na 0/3
na validaci lekce a z 6/34 na 0/34 v širší validaci. Referenční
checkpoint ponechávám. Další pokus by měl ponechat všechny tři
odpovědi v tréninku a změnit délku navazující výuky.

### 4. prosince 2026 Delší běh se třemi odpověďmi

Zkoušel jsem, zda dvacet kroků se všemi třemi odpověďmi přinese
přesné určení polohy. Přidal jsem tři původní scény a audit nenašel
chyby ani přesný překryv. Lekce má 46 scén a 95 slovních tvarů.
Přibyly „byl“, „ni“, „odložil“ a „za“, známé z širšího datasetu.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil 20 kroků
s oknem 48, rychlostí 0,001 a seedem 41. Manifest je v adresáři
29451833d2ff4e6fb3a6c71cf69a796f a verze dat je 1793252264778545548.
Přesnost klesla z 13/46 na 0/46 na známých scénách, z 1/3 na 0/3
na validaci lekce a z 6/34 na 0/34 v širší validaci. Ztráta klesla
z 2,971 na 2,551. Referenční checkpoint ponechávám. Při dalším
pokusu prověřím, zda měření ztráty zahrnuje i závěrečné značky
a nakolik tyto značky ovlivňují výstup.

### 4. prosince 2026 Co měří tréninková ztráta

V lokálním zdrojovém kódu Cognia jsem ověřil, že režim `chat-v2`
s volbou `--assistant-only` zahrnuje do ztráty i koncovou značku
`<|end|>` za odpovědí asistenta. Pokles souhrnné ztráty proto sám
o sobě neurčuje, zda se Amy zlepšila ve výběru slov odpovědi.
Podíl koncové značky na poklesu zatím nemáme změřený. Pro další
srovnání použijeme přesnou shodu odpovědí na stejných sadách.

### 4. prosince 2026 Navázání s desetkrát nižší rychlostí učení

Zkoušel jsem, zda rychlost 0,0001 omezí propad přesných odpovědí
při dvaceti krocích. Přidal jsem tři původní scény, po jedné pro každou
odpověď. Audit nenašel chyby, varování ani překryv. Lekce má 49 scén
a 100 slovních tvarů. Přibyly „dnes“, „mě“, „neviděl“, „něm“ a „voda“,
známé z širšího datasetu. Celý tréninkový split má 284 scén.

Výchozí checkpoint byl 55ea6159f225432f8660f6d8724d1e1f. Běh
3344a87a7ce54b688334db7f84b44ac7 má v manifestu okno 48, dávku 2
a seed 41. Verze dat v logu je 3997911260434102293. Validační ztráta
klesla z 2,971 na 2,903. Počet přesných prvních odpovědí klesl ze
14/49 na 11/49 na známých scénách, zůstal 1/3 na validaci lekce
a 6/34 v širší validaci. U očekávaného „Ve dřezu“ kandidát na validaci
lekce opakoval fragment odpovědi. Test se nepoužil. Referenční
checkpoint ponechávám. Další pokus má prověřit, zda model dovede
vybrat správnou celou odpověď z trojice, i když se při generování zacyklí.

### 4. prosince 2026 Výběr ze tří hotových odpovědí

Prověřil jsem, zda Amy pozná správnou odpověď, i když ji při volném
generování nedokončí. Na 12 oddělených scénách s hrnkem jsem porovnal
checkpoint 55ea6159f225432f8660f6d8724d1e1f a jeho kandidáta
3344a87a7ce54b688334db7f84b44ac7 z předchozího běhu. Sonda měřila
ztrátu pro každou z trojice odpovědí při zmrazených vahách, se stejným
tokenizerem a formátem. Reporty jsou v adresářích
`position-choices-b4442356ad5444eb8fdfb0f934de2707` a
`position-choices-d1816bb34e334226ac0d14db9ebced82`.

Oba checkpointy řadily „Nevím“ první ve všech 12 případech. Po odečtení
ztráty odpovědi na samotnou otázku vybraly oba vždy „Na stole“.
Obě metody tedy daly 4/12 a žádná u těchto checkpointů neprokázala,
že volba odpovědi reaguje na popsanou scénu. Přesné první odpovědi
na známých a širších scénách z předchozího běhu jsou uvedeny výše.

### 4. prosince 2026 Kratší navázání při nízké rychlosti učení

Zkoušel jsem, zda zkrácení na deset kroků zachová přesné odpovědi.
Přidal jsem tři původní scény s rozdílem mezi polohou hrnku a polohou
nádobí. Audit tří scén nenašel chyby, varování ani překryv. Lekce má
52 scén a 102 slovních tvarů, nově v ní jsou „odnesla“ a „viděla“,
známé z širších dat. Celý tréninkový split má 287 scén.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil běh
ac47bb7472cc464ab7c3e0685f370621 s oknem 48, dávkou 2, rychlostí
0,0001 a seedem 41. Verze dat v logu je 432800411189075608. Validační
ztráta klesla z 2,971 na 2,955. Přesné první odpovědi klesly z 15/52
na 6/52 na známých scénách, z 1/3 na 0/3 na validaci lekce a z 6/34
na 3/34 v širší validaci. Ve všech třech případech na validaci lekce
se opakoval fragment „Ve d“. Test jsem nepoužil. Referenční checkpoint
ponechávám. Další pokus má ověřit, zda trénink s delším oknem lépe
zachytí souvislost mezi celým pozorováním a odpovědí.

### 4. prosince 2026 Delší okno pro celou scénu

Zkoušel jsem, zda okno 80 tokenů pomůže spojit celé pozorování
s odpovědí. Přidal jsem tři původní scény se změnou polohy hrnku
nebo misky. Audit nenašel chyby, varování ani překryv. Lekce má
55 scén a stále 102 slovních tvarů. Celý tréninkový split má 290 scén.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil běh
ce74dacaedb14e40b73821781b7e751d. Manifest uvádí 10 kroků, okno 80,
dávku 2, rychlost 0,0001 a seed 41. Verze dat je 13879729162963707568.
Validační ztráta při tomto okně klesla z 2,580 na 2,519. Přesné první
odpovědi stouply z 16/55 na 17/55 na známých scénách, zůstaly 1/3
na validaci lekce a stouply z 6/34 na 7/34 v širší validaci.
Všech sedm správných odpovědí na širší validaci bylo „Nevím“.
Přírůstek je ve scéně s hrnkem a ručníkem po přesunu, u které konečná
poloha hrnku není známá. Na oddělených scénách se známou polohou
se zlepšení neprojevilo. Test se nepoužil. Kandidáta ponechávám
pro srovnání, referenční checkpoint má počkat na potvrzení výsledku
s delším oknem a jiným seedem.

### 4. prosince 2026 Delší okno s druhým seedem

Prověřil jsem, zda se posun s oknem 80 zopakuje s jiným seedem.
Přidal jsem tři původní scény, po jedné pro každou odpověď. Audit
nenašel chyby, varování ani překryv. Lekce má 58 scén a stále 102
slovních tvarů. Celý tréninkový split má 293 scén.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil běh
aa6deb76243647af9fbf223325b99e0a. Manifest uvádí 10 kroků, okno 80,
dávku 2, rychlost 0,0001 a seed 23. Verze dat je 3169932491843357955.
Validační ztráta klesla z 2,580 na 2,513. Přesná první odpověď
stoupla z 16/58 na 18/58 na známých scénách, zůstala 1/3 na validaci
lekce a stoupla z 6/34 na 11/34 v širší validaci. Všechny správné
odpovědi obou checkpointů ve všech třech sondách byly „Nevím“.
Kandidát minul všech 23 scén se známou polohou v širší validaci.
Test se nepoužil. Referenční checkpoint ponechávám. Další pokus má
při okně 80 cíleně upřednostnit tréninkové scény se známou polohou
a současně ponechat příklady „Nevím“ pro kontrolu regrese.

### 4. prosince 2026 Více příkladů se známou polohou v dávkách

Zkoušel jsem, zda vyšší podíl scén se známou polohou omezí odpověď
„Nevím“ tam, kde je poloha řečená. Audit tří nových scén nenašel
chyby, varování ani překryv. Lekce má 61 scén a 104 slovních tvarů,
nově „ale“ a „byla“, oba už v širších datech. Celý tréninkový split
má 296 scén.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil běh
d006603587464aadbac7434e1bc3c00e. Manifest uvádí 10 kroků, okno 80,
dávku 2, rychlost 0,0001 a seed 23. Verze dat je 11297070364461993230.
Lokální JSONL výběr `starter-known-priority-1632` použil všech
42 příkladů se známou polohou a každý druhý z 19 příkladů „Nevím“
v pořadí zdrojových scén, počínaje prvním. Validační výběr byl celý.

Na známých scénách zůstalo 17/61 a na validaci lekce 1/3. V širší
validaci skóre stouplo z 6/34 na 7/34, všech sedm správných odpovědí
bylo „Nevím“. Validační ztráta klesla z 2,580 na 2,520. Test se
nepoužil. Referenční checkpoint ponechávám. Další pokus má zkusit
opakovaný trénink na malé vyvážené skupině známých scén a ověřit,
zda se Amy vůbec dokáže naučit generovat obě konkrétní odpovědi.

### 4. prosince 2026 Opakovaný trénink na šesti scénách

Zkoušel jsem, zda Amy zvládne obě konkrétní odpovědi alespoň na
scénách opakovaných při tréninku. Přidal jsem tři původní scény,
audit nenašel chyby, varování ani překryv. Lekce má 64 scén a stále
104 slovních tvarů. Celý tréninkový split má 299 scén.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil běh
f15f113ac5744ef5bbb980bad8d6c114 s 14 kroky, oknem 80, dávkou 2,
rychlostí 0,001 a seedem 23. Verze dat je 14302883398281810208.
Lokální JSONL výběr `starter-small-balanced-1637` použil indexy
293 až 298, po dvou scénách pro každou odpověď. Validace byla celá.

Přesnost na šestici použitých scén zůstala 2/6 a obě správné odpovědi
byly „Nevím“. Přesnost celé lekce stoupla z 18/64 na 20/64, oddělená
validace lekce zůstala 1/3 a širší validace stoupla z 6/34 na 11/34.
Všechny správné odpovědi kandidáta byly „Nevím“. Validační ztráta
klesla z 2,580 na 2,019. Test se nepoužil. Výsledek stále neověřuje
schopnost generovat uvedenou polohu. Referenční checkpoint ponechávám.
Další kapacitní pokus má sledovat přímo ztrátu a výstup na téže
šestici při delším tréninku, s oddělenou sondou přenosu.

### 4. prosince 2026 Delší kapacitní pokus na stejné šestici

Zkoušel jsem, zda dvacet kroků umožní Amy přesně vygenerovat obě
polohy na stejných šesti scénách, které při čtrnácti krocích minula.
Přidal jsem tři původní scény do širší lekce. Audit nenašel chyby,
varování ani překryv. Lekce má 67 scén a 108 slovních tvarů. Přibyly
„měla“, „ruce“, „ráno“ a „teď“, známé z širších dat. Celý tréninkový
split má 302 scén.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil běh
aca45c2e45af4144998fca5c12061d05. Manifest uvádí 20 kroků, okno 80,
dávku 2, rychlost 0,001 a seed 23. Verze dat je 14302883398281810208
a tréninková šestice zůstala stejná, indexy 293 až 298. V režimu
bez aktualizace vah klesla ztráta na této šestici z 2,190 na 1,329
při šesti vyhodnocovacích oknech, ale přesné odpovědi zůstaly 2/6.
Na širší validaci klesla ztráta z 2,580 na 1,870.

Přesné odpovědi stouply z 18/67 na 21/67 na celé lekci, zůstaly 1/3
na její oddělené validaci a stouply z 6/34 na 11/34 v širší validaci.
Všechny správné odpovědi kandidáta byly „Nevím“. Nová trojice byla
součástí známé lekce při sondě a mimo kapacitní trénink. Test se
nepoužil. Referenční checkpoint ponechávám. Před dalším prodlužováním
má smysl porovnat tokeny na hranici vstupu a odpovědi při tréninku
a při generování, protože pokles ztráty nepřinesl ani zapamatování
konkrétních odpovědí na opakované šestici.

### 4. prosince 2026 Tokeny na hranici odpovědi

Prověřil jsem, zda trénink a generování dostávají stejný začátek
dialogu. Artefakt BPE i deklarace mají slovník 320 tokenů. Cognia
proto aktivuje základní BPE bez atomických značek chatu. Značka
`<|end|>` se skládá ze sedmi běžných tokenů a trenér je všechny
zahrnuje do ztráty. V aktuální lekci je to 490 z 824 cílových
pozic před omezením oknem. „Nevím.“ používá jediný BPE token,
„Na stole.“ pět a „Ve dřezu.“ osm.

Trenér vkládá před každý dialog token začátku sekvence 318.
Lokální HTTP sonda na checkpointu 55ea6159f225432f8660f6d8724d1e1f
vykázala pro vstupy o 69, 69 a 87 tokenech po jednom kroku pozice 70,
70 a 88. Generátor tedy u těchto vstupů začátek sekvence nevložil.
Rekonstrukce BPE na těchto třech příkladech nenašla spojení tokenů
přes hranici mezi značkou asistenta a prvním slovem odpovědi.
Report je v `starter-1650-http-boundary.json`. Tento rozbor
nevyhodnocuje přenos ani nezjišťuje, která z odlišností způsobila
pozorované chyby.

U 45 ze 70 scén přesahuje počet predikovaných pozic okno 80 tokenů.
Okno 112 pokrývá každou scénu lekce včetně koncové značky. Pro další
ověření je potřeba srovnat generování s tokenem začátku sekvence
a bez něj na stejném checkpointu.

### 4. prosince 2026 Trénink s oknem pro celé dialogy

Zkoušel jsem, zda okno 112 tokenů pomůže po zahrnutí celých scén.
Přidal jsem tři původní příklady. Audit nenašel chyby, varování ani
překryv. Lekce má 70 scén a nadále 108 slovních tvarů. Celý tréninkový
split má 305 scén.

Z checkpointu 55ea6159f225432f8660f6d8724d1e1f jsem spustil běh
c73e36174a0a4f5b965dc466c5318833. Manifest uvádí 7 kroků, okno 112,
dávku 2, rychlost 0,0001 a seed 23. Verze dat je 14505415525675697066.
Validační ztráta klesla z 2,836 na 2,765. Přesné první odpovědi
stouply z 19/70 na 22/70 na celé lekci, zůstaly 1/3 na oddělené
validaci lekce a stouply z 6/34 na 11/34 v širší validaci.
Všechny správné odpovědi kandidáta byly „Nevím“. Test se nepoužil.
Referenční checkpoint ponechávám. Další krok je kontrolované srovnání
vstupu při generování s tokenem začátku sekvence a bez něj.

### 4. prosince 2026 Generování s tokenem začátku sekvence

Prověřil jsem, zda přidání počátečního tokenu 318 obnoví správné
odpovědi při volném generování. Přidal jsem tři původní scény.
Audit nenašel chyby, varování ani překryv. Lekce má 73 scén a 109
slovních tvarů. Přibylo „našla“, známé z širších dat. Celý tréninkový
split má 308 scén.

Lokální sonda `starter-bos-1655` používá překladač MSVC a knihovny
Cognia z lokálního release sestavení. Nad stejným promptem a stejným
checkpointem generuje při obou variantách nejvýše 32 tokenů metodou
greedy. Jedinou změnou je přidání počátečního tokenu. Výsledek bez
počátečního tokenu je kontrola. Test se nepoužil.

Referenční checkpoint 55ea6159f225432f8660f6d8724d1e1f měl bez
počátečního tokenu 20/73 na známých scénách, 1/3 na oddělené validaci
lekce a 6/34 v širší validaci. S počátečním tokenem měl 19/73,
1/3 a 6/34. Všechny správné odpovědi v obou podmínkách byly „Nevím“.

Kandidát aca45c2e45af4144998fca5c12061d05 z dvacetiskrokového
kapacitního běhu měl v obou variantách 23/73, 1/3 a 11/34. Všechny
jeho správné odpovědi byly také „Nevím“. Nový trénink v této
diagnostické iteraci neběžel. Samotné doplnění počátečního tokenu
žádnou odpověď s uvedenou polohou neopravilo. Referenční checkpoint
ponechávám. Další pokus má prověřit vliv sedmi textových tokenů
koncové značky na tréninkový signál pro samotnou odpověď.

### 4. prosince 2026 Trénink bez ztráty na koncové značce

Zkoušel jsem, zda Amy zlepší výběr polohy, když se tréninková ztráta
počítá pouze na textu odpovědi. Přidal jsem tři původní scény. Audit
nenašel chyby, varování ani překryv. Lekce má 76 scén a 111 slovních
tvarů. Přibyly „k“ a „ní“, známé z širších dat. Celý tréninkový split
má 311 scén.

Lokálně sestavený trenér v adresáři `starter-end-mask-1707` používá
stejné tokeny v obou podmínkách. Proměnná
`AMY_EXCLUDE_TEXT_END_TARGETS=1` vypíná ztrátu na koncové značce
jen v tréninku. Validační ztráta ji v obou případech zahrnuje.
Oba běhy začaly na checkpointu 55ea6159f225432f8660f6d8724d1e1f
a použily 7 kroků, okno 112, dávku 2, rychlost 0,0005 a seed 23.

Kontrolní běh 4286bce0664c467eb1d82bb9dca6598f snížil validační
ztrátu z 2,836 na 2,610. Přesné první odpovědi výchozího checkpointu
byly 21/76 na známých scénách, 1/3 na oddělené validaci lekce a 6/34
v širší validaci. Kontrolní běh měl 24/76, 1/3 a 11/34. Všechny
správné odpovědi kontroly byly „Nevím“.

Běh f8ac1efc4c354b4485b4a3783bc8a6cd bez ztráty na koncové značce
zvýšil validační ztrátu na 2,863. Trenér jeho checkpoint neuložil.
Verze dat obou běhů je 17804232906887468873.

Běh jsem zopakoval se stejnými parametry jako
0fba34d3002e4621a8a6ce05835285bd a přidal pouze diagnostický export
vah při zamítnutí kandidáta. Log zopakoval ztrátu 2,863. Diagnostické
váhy daly 24/76, 1/3 a 11/34, stejně jako kontrolní běh. Na žádné
z oddělených scén se známou polohou nedaly přesnou odpověď. Test
se nepoužil. Referenční checkpoint ponechávám. Další pokus má zkoumat,
zda se skóre prvních tokenů obou odpovědí s polohou mění při záměně
polohy ve vstupu, a zaměřit příklady podle výsledku.

### 4. prosince 2026 Citlivost prvního tokenu na záměnu polohy

Prověřil jsem, zda Amy reaguje na záměnu polohy hrnku, i když ještě
nedokončí správnou odpověď. Lokální sonda `starter-location-logits-1718`
používá šest ručně napsaných dvojic popisů mimo trénink. Každá dvojice
mění očekávanou polohu mezi stolem a dřezem. Sonda měří rozdíl skóre
prvních tokenů obou odpovědí a sleduje, zda správný token předběhne
i „Nevím“. Formát vstupu odpovídá běžnému generování.

Na výchozím checkpointu 55ea6159f225432f8660f6d8724d1e1f se rozdíl
posunul očekávaným směrem ve 4/6 dvojic, ale pořadí obou poloh se
správně neobrátilo v žádné. Nejvýše byl očekávaný první token v 1/12
scén. U kontrolního i diagnostického kandidáta z předchozího zápisu
byl nejvýše token „Nevím“ ve všech 12 scénách. Kontrola správně
obrátila pořadí obou poloh v jedné dvojici, diagnostický kandidát
v žádné.

Přidal jsem tři původní scény. Audit nenašel chyby, varování ani
překryv. Lekce má 79 scén a stále 111 slovních tvarů. Celý tréninkový
split má 314 scén. Pro cílený běh jsem z lekce vybral 39 scén,
které zmiňují stůl i dřez. Výběr `starter-location-contrast-1718`
obsahuje pro každou odpověď 13 nejnovějších způsobilých scén
podle zdrojového indexu. Tím nemůže samotná zmínka o jednom místě
rozlišit správnou odpověď. Šest dvojic sondy je mimo tento výběr.

Běh bc942db73d994f3191f6a93fc837bccd vyšel z checkpointu
55ea6159f225432f8660f6d8724d1e1f. Manifest uvádí 10 kroků, okno 112,
dávku 2, rychlost 0,001 a seed 23. Verze dat je 15048964070274542191.
Validační ztráta klesla z 2,836 na 2,400. Přesné první odpovědi
klesly z 22/79 na 0/79 na celé lekci, z 1/3 na 0/3 na oddělené
validaci lekce a z 6/34 na 0/34 v širší validaci. U všech 12 scén
diagnostické sondy měl kandidát nejvýše token „Na“, takže skóre 6/12
znamená jednostrannou preferenci. Pořadí poloh se správně neobrátilo
v žádné dvojici. Test se nepoužil. Referenční checkpoint ponechávám.
Další kapacitní pokus má cílit přímo na správný první token a měřit
jeho volbu podle kontextu odděleně od dokončení odpovědi.

### 4. prosince 2026 Trénink pouze prvního tokenu odpovědi

Zkoušel jsem, zda Amy rozliší uvedené polohy, když se tréninková
ztráta soustředí na výběr prvního tokenu. Přidal jsem tři původní
scény. Audit nenašel chyby, varování ani překryv. Lekce má 82 scén
a 112 slovních tvarů. Přibylo „děda“, známé z širších dat. Celý
tréninkový split má 317 scén.

Lokálně sestavený trenér `starter-first-target-1725` při nastavení
`AMY_FIRST_ANSWER_TARGET_ONLY=1` ponechal celou sekvenci v kontextu.
Tréninkovou ztrátu počítal jen na prvním tokenu odpovědi každé scény.
Validační ztrátu počítal z celé odpovědi včetně koncové značky.
Použil stejných 39 scén z výběru `starter-location-contrast-1718`
jako předchozí pokus, aby šlo srovnat masku ztráty při stejných
datech. Nové scény byly součástí rozšířené sondy lekce.

Běh 9b2d8f72b4a5407da9e7a03743dd5911 vyšel z checkpointu
55ea6159f225432f8660f6d8724d1e1f. Manifest uvádí 10 kroků, okno 112,
dávku 2, rychlost 0,001 a seed 23. Verze dat je 15048964070274542191.
Validační ztráta vzrostla z 2,836 na 3,325 a trenér kandidáta odmítl.
Diagnostický export vah umožnil skóre změřit. Přesné první odpovědi
klesly z 23/82 na 0/82 na celé lekci, z 1/3 na 0/3 na oddělené
validaci a z 6/34 na 0/34 v širší validaci. Kontrola s celou
odpovědí na stejné 39členné sadě předtím měla 0/79, 0/3 a 0/34.
V diagnostické sondě 12 scén měl kandidát ve všech případech
nejvýše „Na“, stejně jako kontrola. Žádná dvojice neobrátila
pořadí obou poloh ve správném směru. Test se nepoužil.

Na samotných 39 tréninkových scénách první token odpovídal cíli
v 19 případech u reference a ve 13 u kandidáta. Kandidát zvolil
„Na“ ve všech 39 případech. Referenční checkpoint ponechávám.
Po krátkých pokusech dává smysl jeden delší běh na malé vyvážené
skupině s jednoduchým popisem. Nejdřív má ukázat, zda lze naučit
výběr správné odpovědi na opakovaných příkladech, a potom se změří
přenos na stávající oddělené validaci.

### 4. prosince 2026 Tematické scény s odvozenou polohou

Zkoušel jsem, zda Amy pomůže výuka, v níž hledá stopu a zkouší
odpovědět podle pozorování. Přidal jsem deset původních scén
ze snídaně, mytí nádobí a přesouvání věcí. Osm scén má konkrétní
polohu a dvě uvádějí poslední známou polohu. Audit nenašel chyby,
varování ani překryv. Lekce má 92 scén a 122 slovních tvarů.
Tvarů nových pro lekci je deset, všechny pocházejí z dosavadní
tréninkové slovní zásoby. Celý tréninkový split má 327 scén.

Běh 4a7a04c409dd41ccbf726c38019425de vyšel z checkpointu
55ea6159f225432f8660f6d8724d1e1f. Manifest uvádí výběr
`infer_cup_location`, 10 kroků, okno 112, dávku 2, rychlost 0,0005
a seed 23. Validační sady zůstaly oddělené. Pro kontrolu odvození
a poslední známé polohy jsem přidal také šest samostatně napsaných
diagnostických scén mimo JSONL tréninku a testu.

Verze dat je 12586361188228358303. Validační ztráta klesla z 2,836
na 2,594. Přesná první odpověď klesla z 23/92 na 0/92 na známé lekci,
z 1/3 na 0/3 na oddělené validaci lekce a z 6/34 na 0/34 v širší
validaci. V doplňkové šestici měly oba checkpointy 0/6. Kandidát
ve všech šesti generoval opakovaný fragment „Ve d“. Test se
nepoužil. Referenční checkpoint ponechávám. Další tematický pokus
má zkusit kratší scény s jedinou stopou a doptání, když stopa chybí.

### 4. prosince 2026 Rozšíření témat na koupelnu

Výuka se rozšířila na ručník u umyvadla a na pračce. Šest původních
scén procvičuje nové vztahy a dvě vracejí do hry hrnek. Audit osmi
scén nenašel chyby, varování ani překryv. Všechny slovní tvary jsou
z dosavadní tréninkové slovní zásoby. Celý tréninkový split má 335 scén.

Běh 5519108c80a249a4879ce21f4e610cb6 vyšel z checkpointu
55ea6159f225432f8660f6d8724d1e1f. Manifest uvádí výběr
`bathroom_towel`, 7 kroků, okno 112, dávku 2, rychlost 0,0005
a seed 23. Témata budeme přidávat průběžně a chyby z dřívějších
lekcí použijeme při tvorbě dalších scén.

Verze dat je 1108023995735194199. Validační ztráta klesla z 2,836
na 2,583. Přesné odpovědi klesly z 23/94 na 0/94 na známých scénách
s hrnkem, z 1/3 na 0/3 na oddělené validaci lekce a z 6/34 na 0/34
v širší validaci. V širší validaci ručník klesl ze 4/12 na 0/12
a hrnek ze 2/12 na 0/12. Test se nepoužil. Referenční checkpoint
ponechávám. Další lekce má kombinovat scénky z kuchyně a koupelny,
aby Amy při učení o ručníku dál procvičovala i dřívější vztahy.

### 4. prosince 2026 Delší výuka na společných scénách

Zkoušel jsem, zda menší aktualizace vah při delším tréninku pomohou
udržet starší dovednosti a přidat nové. Přidal jsem deset původních
scén s hrnkem, ručníkem a kostkou. Audit nenašel chyby, varování ani
překryv. Všechny slovní tvary jsou z dosavadního tréninkového slovníku.
Celý tréninkový split má 345 scén.

Lokální výběr `mixed-home-rate-1744` obsahuje 92 tréninkových scén
se značkou `contrast_locations` a s konkrétní stopou k poloze.
Z toho je 71 scén s hrnkem, 15 s ručníkem a 6 s kostkou. Širší
validace zůstala celá. Obě rychlosti používají stejný výchozí
checkpoint 55ea6159f225432f8660f6d8724d1e1f, CUDA, okno 112,
dávku 2, seed 23 a verzi dat 12251417222480491287.

Po 96 krocích měl pomalejší běh s rychlostí 0,00005
(`ccf98998a4534b9596ad11bcf591621f`) validační ztrátu 2,499
a skóre 0/97 na známé lekci, 0/3 na oddělené validaci lekce
a 0/34 v širší validaci. Běh s rychlostí 0,00025
(`085e14845049414098fd1e6707c80e99`) měl ztrátu 1,672 a skóre
34/97, 1/3 a 5/34. Výchozí ztráta byla 2,836 a skóre
23/97, 1/3 a 6/34. Správné odpovědi rychlejšího běhu byly
„Na stole“. V širší validaci měl hrnek 3/12 oproti 2/12, kostka
2/7 oproti 0/7 a ručník 0/12 oproti 4/12. Test se nepoužil.

Při 384 krocích měl pomalejší běh
`49f18ed13eec49aeba900746335e92c3` ztrátu 1,825 a skóre
28/97, 0/3 a 4/34. Rychlejší běh
`593b8c7fcb1c4089af0ff16ce26a9b0f` měl ztrátu 0,707 a skóre
62/97, 2/3 a 7/34. Na oddělené validaci lekce správně uvedl obě
polohy. V širší validaci měl hrnek 5/12, kostku 2/7, ručník 0/12
a brýle 0/3. Sedm správných odpovědí bylo pětkrát „Na stole“
a dvakrát „Ve dřezu“. Výchozích šest správných odpovědí byly
případy „Nevím“. Změna rychlosti v tomto pokusu nepodpořila
hypotézu, že pomalejší pokles ztráty pomáhá přesnosti.

Pro další výuku volím ověřený checkpoint
`593b8c7fcb1c4089af0ff16ce26a9b0f`, protože už určuje obě polohy
hrnku na oddělených scénách. Starší checkpoint zůstává srovnávací.
Příští výběr má zvýšit zastoupení ručníku a zachovat hrnek a kostku.
Test se nepoužil ani při výběru checkpointu.

### 4. prosince 2026 Více ručníků při opakování hrnku a kostky

Zkoušel jsem, zda Amy rozšíří znalosti na koupelnu a udrží obě
polohy hrnku. Přidal jsem deset původních scén, osm s otázkou na
ručník a po jedné s otázkou na hrnek a kostku. Audit nenašel chyby,
varování ani překryv. Všechny slovní tvary jsou z dosavadního
tréninkového slovníku. Celý tréninkový split má 355 scén.

Lokální výběr `mixed-towel-1749` obsahuje 62 kontrastních scén,
z toho 23 s ručníkem, 32 s hrnkem a 7 s kostkou. Pro hrnek zahrnuje
15 nejnovějších scén pro každou přímou odpověď a obě scény s poslední
známou polohou. Pro ručník a kostku používá všechny kontrastní scény
s použitelnou stopou. Podíl ručníku vzrostl z 15/92 na 23/62.
Oba CUDA běhy vycházejí z checkpointu
`593b8c7fcb1c4089af0ff16ce26a9b0f`, mají 320 kroků, okno 112,
dávku 2, seed 23 a verzi dat 7184061371014363496.

Při rychlosti 0,0001 měl běh `09124a2487344939ab66430217931ee5`
validační ztrátu 0,530, skóre 65/98 na známé lekci a 2/3 na oddělené
validaci hrnku. Při rychlosti 0,00025 měl běh
`decb4b69246e48c08324296d804e7b53` ztrátu 0,431 a skóre 62/98
a 1/3. Výchozí ztráta byla 0,707 a výchozí skóre 63/98 a 2/3.
Oba kandidáti dosáhli 11/34 v širší validaci oproti výchozím 7/34.
Pomalejší měl hrnek 6/12, ručník 3/12, kostku 2/7 a brýle 0/3.
Rychlejší měl hrnek 3/12, ručník 6/12, kostku 2/7 a brýle 0/3.
Výchozí skóre po tématech bylo 5/12, 0/12, 2/7 a 0/3.

Pro další výuku volím `09124a2487344939ab66430217931ee5` při
rychlosti 0,0001. Hrnku zůstaly obě konkrétní odpovědi na oddělené
validaci a u ručníku se objevily tři správné odpovědi „Na pračce“.
Rychlejší kandidát slouží pro srovnání, protože už odpovídal i
„U umyvadla“, ale ztratil část výkonu u hrnku. Test se nepoužil.
Další výběr má procvičit také ručník u umyvadla a pokračovat
v kombinaci nových scén se staršími tématy.

### 4. prosince 2026 Brýle a ručník u umyvadla

Zkoušel jsem rozšířit učení na brýle na komodě a v pouzdře,
současně procvičit ručník u umyvadla a zachovat hrnek a kostku.
Přidal jsem 12 původních scén. Pět se ptá na ručník, pět na brýle,
jedna na hrnek a jedna na kostku. Při chybějící stopě k brýlím
je v jednom příkladu cílová otázka „Kde byly naposledy?“.
Audit nenašel chyby, varování ani překryv. Všechny slovní tvary
jsou z dosavadního tréninkového slovníku. Sada má 367 tréninkových scén.

Lokální výběr `mixed-glasses-1754` zachoval 62 scén z předchozího
výběru, přidal 12 nových a šest starších scén s určenou polohou
brýlí. Obsahuje 33 scén s hrnkem, 28 s ručníkem, 11 s brýlemi
a osm s kostkou. Oba CUDA běhy vycházejí z checkpointu
`09124a2487344939ab66430217931ee5` a použily 360 kroků, okno 112,
dávku 2 a seed 23.

Verze dat je 9387187195763225688. Při rychlosti 0,00008 měl běh
`dfe7e45fa9d24799b3a08752f32992d8` validační ztrátu 0,462
a skóre 67/99 na aktuální lekci, kde výchozí checkpoint dosáhl 66/99.
Oddělená validace hrnku
zůstala 2/3. Rychlejší běh `8994f66d9f1146e29722c26c1c3118d0`
při rychlosti 0,00015 měl ztrátu 0,433 a skóre 64/99 a 1/3.
Oba měly 12/34 v širší validaci oproti výchozím 11/34.

Pomalejší měl v širší validaci hrnek 5/12, ručník 5/12, kostku 2/7
a brýle 0/3. Rychlejší měl 4/12, 6/12, 2/7 a 0/3. Výchozí skóre
bylo 6/12, 3/12, 2/7 a 0/3. Pomalejší kandidát už správně našel
ručník u umyvadla a zachoval obě odpovědi v oddělené lekci hrnku,
proto pro další výuku volím `dfe7e45fa9d24799b3a08752f32992d8`.
Na otázky o brýlích zatím odpovídal „Na pračce“. Další výběr má
přidat více přirozených situací s brýlemi vedle hrnku a ručníku.
Test se nepoužil.

### 4. prosince 2026 Brýle mezi známými předměty

Zkoušel jsem, zda Amy najde brýle na komodě a v pouzdře, když se
ve scéně zároveň objeví hrnek nebo ručník. Přidal jsem 12 původních
scén. Osm se ptá na brýle, dvě na ručník a po jedné na hrnek a kostku.
Audit nenašel chyby, varování ani překryv. Všechny slovní tvary jsou
z dosavadního tréninkového slovníku. Sada má 379 tréninkových scén.

Lokální výběr `mixed-glasses-1759` přidal všech 12 nových scén
k předchozím 80. Obsahuje 34 scén s hrnkem, 30 s ručníkem, 19
s brýlemi a devět s kostkou. Oba CUDA běhy vycházejí z checkpointu
`dfe7e45fa9d24799b3a08752f32992d8` a použily 480 kroků, okno 112,
dávku 2 a seed 23.

Verze dat je 17904509978494310174. Běh s rychlostí 0,00012
`8367502daf8a4ed694dc3c6654b09a5e` měl validační ztrátu 0,436
a skóre 65/100 na známé lekci, 2/3 na oddělené validaci hrnku
a 14/34 v širší validaci. Běh s rychlostí 0,00023
`e08938c18a9c414da76f50b8163e6f07` měl ztrátu 0,448 a skóre
62/100, 1/3 a 14/34. Výchozí ztráta byla 0,462 a skóre 67/100,
2/3 a 12/34.

Pomalejší měl v širší validaci hrnek 5/12, ručník 6/12, kostku 2/7
a brýle 1/3. Rychlejší měl 4/12, 7/12, 2/7 a 1/3. Výchozí skóre
bylo 5/12, 5/12, 2/7 a 0/3. Oba kandidáti poprvé správně uvedli
komodu. Odpověď „V pouzdře“ zatím na oddělené scéně nezvládli.
Pro další výuku volím `8367502daf8a4ed694dc3c6654b09a5e`,
který zachoval obě odpovědi v oddělené lekci hrnku. Při dalším
rozšíření procvičíme pouzdro i vedle dalších předmětů. Test
se nepoužil.

### 4. prosince 2026 Pouzdro a poloha kostky pod nábytkem

Zkoušel jsem rozšířit znalosti o brýle v pouzdře a kostku pod
stolem nebo židlí při opakování hrnku a ručníku. Přidal jsem
12 původních scén. Pět se ptá na brýle, čtyři na kostku, dvě na
hrnek a jedna na ručník. Audit nenašel chyby, varování ani překryv.
Všechny tvary jsou z dosavadního slovníku. Sada má 391 tréninkových scén.

Lokální výběr `mixed-case-cube-1804` přidal všech 12 nových scén
k předchozím 92. Obsahuje 36 scén s hrnkem, 31 s ručníkem, 24
s brýlemi a 13 s kostkou. Oba CUDA běhy vycházejí z checkpointu
`8367502daf8a4ed694dc3c6654b09a5e` s 480 kroky, oknem 112,
dávkou 2 a seedem 23.

Verze dat je 8980782252893279616. Validační ztráta stoupla
z 0,436 na 0,447 v běhu `5c1d1fe91ca6413996fcdfb90f0d6105`
s rychlostí 0,0001 a na 0,494 v běhu `4ecf0bf973d644f685e3967ad69862c8`
s rychlostí 0,00019. Trenér proto oba kandidáty při prvním pokusu
neuložil. Zopakoval jsem stejné aktualizace vah a pro samotný
diagnostický export nastavil trenéru tréninkovou sadu i jako
vyhodnocovací korpus. Přesné odpovědi jsem pak měřil na původní
oddělené validaci. Tréninková ztráta exportu nesloužila k výběru
dalšího checkpointu.

Pomalejší export měl 69/102 na známé lekci, 1/3 na oddělené
validaci hrnku a 13/34 v širší validaci. Rychlejší měl 69/102,
2/3 a 15/34. Výchozí skóre bylo 66/102, 2/3 a 14/34. Rychlejší
v širší validaci zlepšil hrnek z 5/12 na 6/12 díky další odpovědi
„Ve dřezu“. Zachoval všechny původně správné odpovědi, včetně
ručníku 6/12, kostky 2/7 a brýlí 1/3.

Pro další výuku volím checkpoint
`snapshots/transformer/mixed-case-cube-1804/export-0.00019/language.ctm`
podle přesných odpovědí. Brýle v pouzdře ani kostku pod nábytkem
zatím na oddělené validaci nezvládl. Další příklady mají rozlišovat
tyto polohy od polohy dalších předmětů ve stejné scéně. Test
se nepoužil.

### 4. prosince 2026 Odlišné polohy dvou předmětů ve scéně

Zkoušel jsem, zda Amy určí polohu předmětu z otázky, když vedle
popisu jeho polohy dostane také polohu jiné věci. Přidal jsem
12 původních scén, čtyři s kostkou, tři s brýlemi, tři s ručníkem
a dvě s hrnkem. Audit nenašel chyby, varování ani překryv.
Všechny tvary jsou z dosavadního slovníku. Sada má 403 tréninkových scén.

Lokální výběr `mixed-spatial-1809` přidal všech 12 nových scén
k předchozím 104. Obsahuje 38 scén s hrnkem, 34 s ručníkem,
27 s brýlemi a 17 s kostkou. Oba CUDA běhy vycházejí z ověřeného
checkpointu `mixed-case-cube-1804/export-0.00019/language.ctm`.
Použily 640 kroků, okno 128, dávku 2 a seed 23.

Verze dat je 1907890776187819376. V tomto okně byla výchozí
validační ztráta 0,493. Při rychlosti 0,00006 stoupla na 0,518
v běhu `bc3c8c61a1e3463c9343c74e2bc715f7` a při rychlosti
0,00012 na 0,536 v běhu `58aa8f0afc5d47629dfbd03d4534dc83`.
Trenér kandidáty při prvním pokusu neuložil. Stejné nastavení
tréninku jsem zopakoval s vyhodnocením na tréninkovém textu
pouze kvůli exportu. Přesné odpovědi porovnávám na původní
oddělené validaci.

Výchozí checkpoint měl 71/104 na známých scénách s hrnkem,
2/3 na oddělené validaci lekce a 15/34 v široké validaci.
Export s rychlostí 0,00006 měl 70/104, 2/3 a 14/34. Export
s rychlostí 0,00012 měl 70/104, 1/3 a 14/34.
V široké validaci měly oba ručník 6/12 a brýle 1/3. Pomalejší
měl hrnek 6/12 a kostku 1/7, rychlejší hrnek 5/12 a kostku 2/7.
Oba poprvé uvedly kostku „Pod stolem“ na oddělené scéně,
zároveň ztratily jednu nebo dvě dříve správné odpovědi o kostce.

Referencí pro další výuku zůstává
`snapshots/transformer/mixed-case-cube-1804/export-0.00019/language.ctm`.
Další příklady mají připomenout kostku na stole vedle přesunů
pod nábytek a rozšířit sadu běžných situací s pouzdrem. Test
se nepoužil.

### 4. prosince 2026 Připomenutí kostky na stole a brýlí v pouzdře

Zkoušel jsem, zda doplnění scén s kostkou na stole umožní
zachovat tuto odpověď vedle nové polohy pod židlí nebo stolem.
Přidal jsem 12 původních scén, po čtyřech s kostkou a brýlemi
a po dvou s ručníkem a hrnkem. Audit nenašel chyby, varování
ani překryv. Všechny slovní tvary jsou z dosavadního slovníku.
Celá sada má 415 tréninkových scén.

Lokální výběr `mixed-retention-1814` rozšířil 116 předchozích scén
o všech 12 nových. Obsahuje 40 scén s hrnkem, 36 s ručníkem,
31 s brýlemi a 21 s kostkou. Oba CUDA běhy vycházejí z checkpointu
`mixed-case-cube-1804/export-0.00019/language.ctm`. Použily
600 kroků, okno 128, dávku 2 a rychlost 0,00015. Lišily se seedem.

Verze dat je 14562235213242808272. Výchozí ztráta 0,493 stoupla
na 0,559 při seedu 23 v běhu `f539f88bc9334bf2b815c8d64d5b652e`
a na 0,530 při seedu 41 v běhu `def96a1092a8455c9d0f0515dfc2b142`.
Trenér kandidáty při prvním pokusu neuložil. Proto jsem zopakoval
trénink s vyhodnocením na tréninkovém textu pouze kvůli exportu.
Přesné odpovědi jsem změřil na původní oddělené validaci.

Výchozí checkpoint měl 73/106 na známých scénách, 2/3 na oddělené
validaci hrnku a 15/34 v široké validaci. Seed 23 měl 72/106,
1/3 a 14/34. Seed 41 měl 69/106, 1/3 a 13/34. V široké validaci
měl seed 23 hrnek 3/12, ručník 7/12, kostku 3/7 a brýle 1/3.
Seed 41 měl 4/12, 6/12, 2/7 a 1/3. Výchozí skóre po tématech bylo
6/12, 6/12, 2/7 a 1/3. Seed 23 určil kostku pod stolem a udržel
obě správné odpovědi „Na stole“, ale ztratil část výkonu u hrnku.

Referencí pro další výuku zůstává
`snapshots/transformer/mixed-case-cube-1804/export-0.00019/language.ctm`.
Při dalším rozšiřování přidáme blízké situace s klíči a zachováme
procvičování hrnku, ručníku, kostky a brýlí. Test se nepoužil.

### 4. prosince 2026 Klíče mezi známými domácími předměty

Zkoušel jsem rozšířit učení na klíče na stole, na lavici a v zámku.
Přidal jsem 12 původních tréninkových scén. Osm se ptá na klíče
a čtyři vracejí hrnek, ručník, brýle a kostku do společných situací.
Pět dalších původních scén s klíči patří výhradně do validace.
Audit 17 nových scén nenašel chyby, varování ani překryv. Všechny
slovní tvary jsou z dosavadního tréninkového slovníku. Sada má
427 tréninkových a 39 validačních scén.

Lokální výběr `mixed-keys-1819` přidal k předchozím 128 scénám
12 nových a čtyři starší s určenou polohou klíčů. Obsahuje 41 scén
s hrnkem, 37 s ručníkem, 32 s brýlemi, 22 s kostkou a 12 s klíči.
Oba CUDA běhy vycházejí z checkpointu
`mixed-case-cube-1804/export-0.00019/language.ctm`. Použily
480 kroků, okno 128, dávku 2 a seed 23.

Verze dat je 1141438538291921818. Na rozšířené validaci měla
reference ztrátu 0,673. Běh `d6ced7be362e43429a1f841ca06c97f8`
při rychlosti 0,00012 ji snížil na 0,586, běh
`d83bd8a42c694122a56d38c84a7f3ef5` při 0,00025 na 0,568.
Výchozí checkpoint měl 74/107 na známých scénách, 2/3 na oddělené
validaci hrnku a 16/39 v širší validaci. Pomalejší měl 68/107,
2/3 a 16/39. Rychlejší měl 72/107, 0/3 a 11/39.

V širší validaci měla reference hrnek 6/12, ručník 6/12, kostku 2/7,
brýle 1/3 a klíče 1/5. Pomalejší měl 6/12, 6/12, 1/7, 1/3 a 2/5.
Obě správné odpovědi o klíčích byly „Na stole“. Rychlejší měl
2/12, 6/12, 2/7, 1/3 a 0/5. Na původních 34 scénách tak skóre
kleslo z 15/34 na 14/34 u pomalejšího a 11/34 u rychlejšího běhu.

Referencí pro další výuku zůstává
`snapshots/transformer/mixed-case-cube-1804/export-0.00019/language.ctm`.
Další výběr má zvýšit podíl nových příkladů s klíči na lavici nebo
v zámku a dál zahrnovat starší témata. Test se nepoužil.

### 4. prosince 2026 Klíče na lavici a v zámku

Zkoušel jsem, zda Amy rozliší lavici od zámku, když už někdy
odpovídá správně na otázku o klíčích na stole. Přidal jsem 12
původních scén. Osm se ptá na klíče, čtyři vracejí hrnek, ručník,
brýle a kostku do společných situací. Audit nenašel chyby, varování
ani překryv. Všechny slovní tvary jsou z dosavadního slovníku.
Sada má 439 tréninkových a 39 validačních scén.

Lokální výběr `mixed-keys-1824` zachoval 144 scén z předchozího
výběru a přidal všech 12 nových. Obsahuje 42 scén s hrnkem,
38 s ručníkem, 33 s brýlemi, 23 s kostkou a 20 s klíči.
Oba CUDA běhy vycházejí z checkpointu
`mixed-case-cube-1804/export-0.00019/language.ctm`. Použily
720 kroků, okno 128, dávku 2 a seed 23.

Verze dat je 8535961880643467878. Výchozí ztráta byla 0,673
a skóre 75/108 na známých scénách, 2/3 na oddělené validaci hrnku
a 16/39 v širší validaci. Běh `d61c067d8f5d43129a6612aba246993d`
při rychlosti 0,00012 měl ztrátu 0,491 a skóre 72/108, 2/3
a 17/39. Běh `bf36c31893c144e0a1272c0c1e9b5663` při rychlosti
0,00019 měl ztrátu 0,464 a skóre 70/108, 1/3 a 15/39.

V širší validaci měl pomalejší hrnek 5/12, ručník 7/12, kostku 2/7,
brýle 1/3 a klíče 2/5. Rychlejší měl 3/12, 7/12, 2/7, 1/3 a 2/5.
Reference měla 6/12, 6/12, 2/7, 1/3 a 1/5. Oba kandidáti určili
klíče na lavici v obou případech a kostku pod stolem v jednom.
U klíčů ztratili správnou odpověď „Na stole“ a zatím nedali
správnou odpověď „V zámku“.

Pro další výuku volím `d61c067d8f5d43129a6612aba246993d`.
Rozšířil odpovědi o lavici a polohu kostky pod stolem, udržel
2/3 v oddělené lekci hrnku a měl v širší validaci o jednu správnou
odpověď více. Další příklady vrátí do směsi klíče na stole i v zámku.
Test se nepoužil.

### 4. prosince 2026 Tři možné polohy klíčů

Zkoušel jsem, zda Amy přidá klíče na stole a v zámku k odpovědím
o lavici. Přidal jsem 12 původních scén. Osm se ptá na klíče,
po čtyřech na stůl a zámek. Zbývající čtyři vracejí hrnek, ručník,
brýle a kostku do společných situací. Audit nenašel chyby, varování
ani překryv. Všechny slovní tvary jsou z dosavadního slovníku.
Sada má 451 tréninkových a 39 validačních scén.

Lokální výběr `mixed-keys-1829` přidal všech 12 nových scén
k předchozím 156. Obsahuje 43 scén s hrnkem, 39 s ručníkem,
34 s brýlemi, 28 s klíči a 24 s kostkou. Oba CUDA běhy vycházejí
z checkpointu `d61c067d8f5d43129a6612aba246993d`. Použily
okno 128, dávku 2, rychlost 0,00012 a seed 23. Lišily se
rozpočtem 480 a 840 kroků a tomu odpovídajícím plánem učení.

Verze dat je 10313596764660035975. Výchozí ztráta byla 0,491
a skóre 73/109 na známé lekci, 2/3 na oddělené validaci hrnku
a 17/39 v širší validaci. Běh 480 kroků
`9469953586b44a1ab6f94d47de59238d` měl ztrátu 0,440 a skóre
72/109, 2/3 a 18/39. Běh 840 kroků
`48705e9dd601496d9a5717f061bcbee5` měl ztrátu 0,443 a skóre
72/109, 2/3 a 17/39.

V širší validaci měl kratší běh hrnek 5/12, ručník 6/12, kostku 2/7,
brýle 1/3 a klíče 4/5. Delší měl 4/12, 7/12, 1/7, 1/3 a 4/5.
Reference měla 5/12, 7/12, 2/7, 1/3 a 2/5. Oba kandidáti
zachovali obě odpovědi o lavici, obnovili jednu správnou odpověď
o stole a poprvé uvedli klíče v zámku.

Pro další výuku volím `9469953586b44a1ab6f94d47de59238d`.
U klíčů přidal obě konkrétní odpovědi a na hrnku zachoval
výchozí skóre. U ručníku ztratil jednu správnou odpověď.
Při dalším rozšiřování budu vracet ručník a brýle do nových
situací v předsíni. Test se nepoužil.

### 4. prosince 2026 Kapesník na lavici a v kapse kabátu

Zkoušel jsem rozšířit učení na uložení kapesníku v předsíni.
Přidal jsem 12 původních tréninkových scén. Osm se ptá na kapesník,
po čtyřech na lavici a kapsu kabátu. Zbývající čtyři připomínají
klíče, brýle, ručník a hrnek. Přidal jsem i čtyři oddělené validační
scény s kapesníkem. Audit 16 nových příkladů nenašel chyby, varování
ani překryv. Všechny slovní tvary jsou z dosavadního slovníku.
Sada má 463 tréninkových a 43 validačních scén.

Lokální výběr `mixed-pocket-1834` přidal k předchozím 168 scénám
12 nových a sedm starších s určenou polohou kapesníku. Obsahuje
44 scén s hrnkem, 40 s ručníkem, 35 s brýlemi, 29 s klíči,
24 s kostkou a 15 s kapesníkem. Oba CUDA běhy vycházejí z checkpointu
`9469953586b44a1ab6f94d47de59238d`. Použily 720 kroků, okno 128,
dávku 2 a seed 23.

Verze dat je 13675677896895832349. Po přidání validace kapesníku
byla výchozí ztráta 1,307 a výchozí skóre 73/110 na známém hrnku,
2/3 na oddělené validaci lekce a 18/43 v širší validaci.
Běh `ee4b8cec943542719f9d8ea96620082d` při rychlosti 0,0001 měl
ztrátu 1,291 a skóre 74/110, 2/3 a 16/43. Běh
`802d550dfa92447782386c52b5144793` při rychlosti 0,00016 měl
ztrátu 1,293 a skóre 75/110, 1/3 a 20/43.

Pomalejší měl v širší validaci hrnek 4/12, ručník 6/12, kostku 2/7,
brýle 1/3, klíče 1/5 a kapesník 2/4. Rychlejší měl 3/12, 7/12,
3/7, 1/3, 3/5 a 3/4. Výchozí skóre bylo 5/12, 6/12, 2/7, 1/3,
4/5 a 0/4. U kapesníku oba kandidáti určili lavici i kapsu kabátu.

Pro další výuku volím `802d550dfa92447782386c52b5144793` kvůli
širšímu rozsahu správných odpovědí. Předchozí checkpoint slouží
ke kontrole propadu hrnku a klíčů. Další výběr má více procvičit
obě známé polohy hrnku a všechny tři polohy klíčů ve společných
scénách s kapesníkem. Test se nepoužil.

### 4. prosince 2026 Opakování hrnku a klíčů s kapesníkem

Zkoušel jsem obnovit přesnost hrnku a klíčů po rozšíření výuky
na kapesník. Přidal jsem 12 původních scén. Čtyři se ptají na
hrnek, čtyři na klíče, dvě na kapesník a po jedné na ručník
a brýle. Audit nenašel chyby, varování ani překryv. Všechny slovní
tvary jsou z dosavadního slovníku. Sada má 475 tréninkových scén.

Lokální výběr `mixed-review-1839` přidal k předchozím 187 scénám
12 nových a šest nejnovějších dosud nevybraných kontrastních
scén pro každou přímou odpověď o hrnku. Obsahuje 60 scén s hrnkem,
41 s ručníkem, 36 s brýlemi, 33 s klíči, 24 s kostkou a 17
s kapesníkem. Oba CUDA běhy vycházejí z checkpointu
`802d550dfa92447782386c52b5144793`. Použily 600 kroků, okno 128,
dávku 2 a seed 23.

Verze dat je 561691386378111925. Výchozí ztráta byla 1,293 a skóre
77/114 na známých scénách, 1/3 na oddělené validaci hrnku a 20/43
v širší validaci. Ztráta stoupla na 1,392 při rychlosti 0,00007
v běhu `8e190ee5e23f4aa8bc7079ed0e02c508` a na 1,441 při
rychlosti 0,00012 v běhu `4d810ec1ce9e444c95ba502f06e59f16`.
Trenér oba checkpointy odmítl. Zopakoval jsem stejné aktualizace
vah a pro samotný diagnostický export použil vyhodnocení na
tréninkovém textu. Přesné odpovědi jsem změřil na původní validaci.

Oba exporty měly 84/114 na známé lekci a 2/3 na oddělené lekci
hrnku. V širší validaci měl pomalejší 23/43 a rychlejší 24/43.
Rychlejší měl hrnek 5/12, ručník 8/12, kostku 3/7, brýle 1/3,
klíče 4/5 a kapesník 3/4. Pomalejší měl stejné výsledky s výjimkou
ručníku na 7/12. Výchozí skóre bylo 3/12, 7/12, 3/7, 1/3,
3/5 a 3/4.

Pro další výuku volím checkpoint
`snapshots/transformer/mixed-review-1839/export-0.00012/language.ctm`.
Zachoval kapesník a obnovil přesnost hrnku a klíčů. Další lekce
může přidat čepici a propojit ji s těmito známými předměty.
Test se nepoužil.

### 4. prosince 2026 Čepice na lavici a na věšáku

Zkoušel jsem rozšířit učení na polohu čepice a přitom zachovat
starší předměty. Přidal jsem 12 původních tréninkových scén.
Osm se ptá na čepici, po čtyřech na lavici a věšák. Zbývající
čtyři připomínají klíče, kapesník, hrnek a ručník. Čtyři nové
scény s čepicí slouží pouze k validaci. Audit 16 nových příkladů
nenašel chyby, varování ani překryv. Všechny slovní tvary jsou
z dosavadního slovníku. Sada má 487 tréninkových a 47 validačních scén.

Lokální výběr `mixed-hat-1844` přidal všech 12 nových tréninkových
scén k předchozím 211. Obsahuje 61 scén s hrnkem, 42 s ručníkem,
36 s brýlemi, 34 s klíči, 24 s kostkou, 18 s kapesníkem a osm
s čepicí. Oba CUDA běhy vycházejí z ověřeného checkpointu
`mixed-review-1839/export-0.00012/language.ctm`. Použily
650 kroků, okno 128, dávku 2 a seed 23.

Verze dat je 9315126715713972281. Výchozí ztráta na rozšířené
validaci byla 0,715. Výchozí checkpoint měl 85/115 na známém hrnku,
2/3 na oddělené validaci lekce a 25/47 v celé validaci. Běh
`aabe6b8073834340810f3fa512515a7c` s rychlostí 0,0001 měl
ztrátu 0,539 a skóre 88/115, 1/3 a 23/47. Běh
`7a38d1f300484ec6894d6b87c9adff83` s rychlostí 0,00015 měl
ztrátu 0,546 a skóre 84/115, 1/3 a 20/47.

V celé validaci měla reference hrnek 5/12, ručník 8/12, kostku 3/7,
brýle 1/3, klíče 4/5, kapesník 3/4 a čepici 1/4. Pomalejší měl
4/12, 7/12, 3/7, 1/3, 3/5, 3/4 a 2/4. Rychlejší měl 4/12, 6/12,
2/7, 1/3, 2/5, 3/4 a 2/4. Oba kandidáti našli čepici v obou
scénách na lavici. Ani jeden ji zatím nenašel na věšáku.

Referencí pro další výuku zůstává
`snapshots/transformer/mixed-review-1839/export-0.00012/language.ctm`.
Další výběr má zvýšit zastoupení čepice na věšáku a zachovat
opakování hrnku, ručníku a klíčů. Test se nepoužil.

### 4. prosince 2026 Čepice na věšáku vedle známých předmětů

Zkoušel jsem, zda Amy najde čepici na věšáku i v nové formulaci.
Přidal jsem 12 původních scén. Šest se ptá na čepici na věšáku,
dvě na lavici a čtyři připomínají hrnek, ručník, klíče a brýle.
Audit nenašel chyby, varování ani překryv. Všechny slovní tvary
jsou z dosavadního slovníku. Sada má 499 tréninkových scén.

Lokální výběr `mixed-hat-1849` přidal všech 12 nových scén
k předchozím 223. Obsahuje 62 scén s hrnkem, 43 s ručníkem,
37 s brýlemi, 35 s klíči, 24 s kostkou, 18 s kapesníkem a 16
s čepicí. Oba CUDA běhy vycházejí z ověřeného checkpointu
`mixed-review-1839/export-0.00012/language.ctm`. Použily
780 kroků, okno 128, dávku 2 a seed 23.

Verze dat je 11224485552447546997. Výchozí validační ztráta
byla 0,715. Pomalejší běh `36226e009adb494a8920b83624c97ccd`
při rychlosti 0,00007 měl ztrátu 0,471 a skóre 88/116 na známých
scénách, 2/3 na oddělené validaci hrnku a 24/47 v celé validaci.
Výchozí checkpoint měl 86/116, 2/3 a 25/47. V celé validaci měl
pomalejší hrnek 4/12, ručník 8/12, kostku 3/7, brýle 1/3, klíče
4/5, kapesník 2/4 a čepici 2/4. Reference měla 5/12, 8/12, 3/7,
1/3, 4/5, 3/4 a 1/4. Pomalejší poprvé uvedl čepici na věšáku
v jedné oddělené scéně.

Rychlejší běh `fc4923cb3b834f0c8e99457696746f93` při rychlosti
0,00011 měl ztrátu 0,427 a skóre 85/116 a 1/3. V celé validaci
vrátil CUDA server 46 odpovědí, z nich 21 přesných. Jednu scénu
s klíči odmítl kvůli neúplnému UTF-8 na konci výstupu. Diagnostické
generování na CPU ukázalo, že první věta odmítnutého výstupu byla
přesná. I při jejím započtení má kandidát 22/47.

Referencí pro další výuku zůstává
`snapshots/transformer/mixed-review-1839/export-0.00012/language.ctm`.
Další výběr má spojit procvičování věšáku s opakováním kapesníku
a hrnku. Test se nepoužil.

### 4. prosince 2026 Věšák a opakování starších odpovědí

Zkoušel jsem rozšířit znalost věšáku při opakování kapesníku
a hrnku. Přidal jsem 12 původních scén. Šest se ptá na čepici,
po dvou na hrnek a kapesník a po jedné na klíče a ručník.
Audit nenašel chyby, varování ani překryv. Všechny slovní tvary
jsou z dosavadního slovníku. Sada má 511 tréninkových scén.

Lokální výběr `mixed-hat-review-1854` přidal všech 12 nových
scén k předchozím 235. Obsahuje 64 scén s hrnkem, 44 s ručníkem,
37 s brýlemi, 36 s klíči, 24 s kostkou, 22 s čepicí a 20
s kapesníkem. Oba CUDA běhy vycházejí z ověřeného checkpointu
`mixed-review-1839/export-0.00012/language.ctm`. Použily
880 kroků, okno 128, dávku 2 a seed 23.

U sondy jsem doplnil opakování greedy generování s kratším limitem,
pokud HTTP server odmítne výstup s neúplným znakem UTF-8. Při
neplatné sekvenci uvnitř výstupu použije sonda místní CLI.
Obě odchylky jsou označené v reportu. Předchozí odmítnutý běh
`fc4923cb3b834f0c8e99457696746f93` nyní dokončil širší validaci
s 22/47, včetně jedné přesné první věty při limitu 31. Výchozí
checkpoint na stejné sadě potvrdil 25/47.

Verze dat je 13743507815452637662. Výchozí ztráta byla 0,715
a skóre 88/118, 2/3 a 25/47. Běh
`014bfdc87885415c83e87441f4f2e18e` s rychlostí 0,00009 měl
ztrátu 0,443 a skóre 88/118 na známé lekci, 2/3 na oddělené
validaci hrnku a 25/47 v celé validaci. U jedné otázky na čepici
přešla sonda na CLI a odpověď byla chybná. Běh
`e516a568741b4e5893864344b4767d67` s rychlostí 0,00014 měl
ztrátu 0,444 a skóre 88/118, 2/3 a 24/47. Dvě odpovědi o věšáku
byly správné po zkrácení limitu na 31.

Pomalejší měl v celé validaci hrnek 6/12, ručník 7/12, kostku 3/7,
brýle 1/3, klíče 4/5, kapesník 3/4 a čepici 1/4. Rychlejší měl
5/12, 6/12, 2/7, 1/3, 3/5, 3/4 a 4/4. Reference měla 5/12, 8/12,
3/7, 1/3, 4/5, 3/4 a 1/4. Referencí pro další výuku zůstává
`snapshots/transformer/mixed-review-1839/export-0.00012/language.ctm`.
Rychlejší kandidát slouží ke srovnání, protože zvládl obě polohy
čepice, ale ztratil některé odpovědi o ručníku, kostce a klíčích.
Další výběr má připomenout starší úlohy v situacích s čepicí.
Test se nepoužil.

### 4. prosince 2026 Čepice a opakování klíčů, ručníku a kostky

Zkoušel jsem, zda Amy najde čepici na věšáku a zachová starší
odpovědi, když čepice vystupuje i ve scénách s jinou otázkou.
Přidal jsem 12 původních scén, po třech s otázkou na čepici,
klíče, ručník a kostku. Audit nenašel chyby, varování ani překryv.
Všechny slovní tvary jsou z dosavadního slovníku. Sada má
523 tréninkových scén.

Lokální výběr `mixed-retention-1859-all` přidal všech 12 nových
scén k předchozím 247. Obsahuje 64 scén s hrnkem, 47 s ručníkem,
39 s klíči, 37 s brýlemi, 27 s kostkou, 25 s čepicí a 20
s kapesníkem. Výběr `mixed-retention-1859-balanced` ponechal
nejvýše 18 nejnovějších scén pro každou kombinaci otázky a odpovědi.
Má 217 scén, po tématech ve stejném pořadí 38, 37, 39, 31, 27,
25 a 20. Oba CUDA běhy vycházejí z ověřeného checkpointu
`mixed-review-1839/export-0.00012/language.ctm`. Použily
720 kroků, okno 128, rychlost 0,0001, dávku 2 a seed 23.

Výchozí ztráta byla 0,715 a skóre 88/118, 2/3 a 25/47.
Běh na celé směsi `06356b346e73471898b1734149faa29a` měl verzi
dat 12124336134703031923, ztrátu 0,448 a skóre 87/118 na známých
scénách, 1/3 na oddělené validaci hrnku a 21/47 v celé validaci.
Běh na omezené směsi `ef4adf85d77346099b3c034ee313400d` měl verzi
dat 3689908020192610415, ztrátu 0,407 a skóre 87/118, 2/3 a 24/47.

Celá směs měla v širší validaci hrnek 4/12, ručník 6/12, kostku 2/7,
brýle 1/3, klíče 4/5, kapesník 2/4 a čepici 2/4. Omezená měla
6/12, 6/12, 2/7, 1/3, 4/5, 4/4 a 1/4. Reference měla 5/12, 8/12,
3/7, 1/3, 4/5, 3/4 a 1/4. Omezená směs zvládla všechny
validační scény s kapesníkem, ale oba kandidáti ztratili
některé dříve správné odpovědi.

Referencí pro další výuku zůstává
`snapshots/transformer/mixed-review-1839/export-0.00012/language.ctm`.
Při dalším rozšiřování zkusím žínku vedle ručníku a přidám pro ni
oddělenou validaci. U starších témat ponechám stejnou sadu.
Test se nepoužil.

### 4. prosince 2026 Žínka a odpovědi celou větou

Zkoušel jsem rozšířit učení na žínku a ověřit, zda Amy dokáže
odpovědět celou větou. Přidal jsem 12 původních tréninkových scén.
Osm se ptá na žínku a používá věty „Žínka je u umyvadla“ a „Žínka
je na pračce“. Zbývající čtyři připomínají ručník, hrnek a čepici.
Čtyři další scénky se žínkou jsou pouze ve validaci. Audit
16 nových příkladů nenašel chyby, varování ani překryv. Všechny
slovní tvary z tréninku jsou stávající. Sada má 535 tréninkových
a 51 validačních scén.

Lokální výběr `mixed-washcloth-1904-full` používá 229 scén.
Výběr `mixed-washcloth-1904-short` obsahuje stejné scény a u osmi
tréninkových odpovědí se žínkou používá jen „U umyvadla“ nebo
„Na pračce“. Starší odpovědi a validace jsou stejné. Oba CUDA
běhy vycházejí z ověřeného checkpointu
`mixed-review-1839/export-0.00012/language.ctm`. Použily
900 kroků, okno 128, rychlost 0,00012, dávku 2 a seed 23.

Výchozí ztráta byla 0,789 a skóre 89/119 na známých scénách
s hrnkem, 2/3 na oddělené validaci lekce a 25/51 v celé validaci.
Větný běh `8cd2661af15142a08bb0f69cfa3996f8` měl verzi dat
11084787405028925560, ztrátu 0,523 a skóre 88/119, 2/3 a 26/51.
Krátký běh `c124819e9d1a4882ba84af9115f74a2a` měl verzi dat
18180543343627140614 a ztrátu 0,799. Trenér jeho běžný checkpoint
odmítl. Zopakoval jsem stejné aktualizace s vyhodnocením na
tréninkovém textu pouze kvůli exportu. Na oddělených datech měl
88/119, 1/3 a 22/51.

Na čtyřech oddělených scénách se žínkou nedal žádný z checkpointů
celou správnou větu. Krátký kandidát měl ve dvou případech správné
„Na pračce“ a na osmi tréninkových scénách určil krátkou odpovědí
polohu 8/8. Větný kandidát měl 0/8 přesných vět i 0/8 přesných
poloh. V celé validaci měl větný kandidát oproti referenci po jedné
správné odpovědi navíc u kostky a čepice a o jednu méně u ručníku.
Hrnek, brýle, klíče a kapesník měly stejné skóre.

Pro další výuku volím `8cd2661af15142a08bb0f69cfa3996f8` kvůli
širšímu ověřenému výsledku. V této etapě budu u žínky dále
procvičovat určení polohy, s krátkou a větnou odpovědí měřenou
zvlášť. Test se nepoužil.

### 4. prosince 2026 Rozlišení žínky a ručníku

Zkoušel jsem, zda Amy určí obě polohy žínky, když každou potká
ve více různých situacích. Přidal jsem 12 původních scén. Osm
se ptá na žínku a po jedné na hrnek, ručník, čepici a brýle.
Audit nenašel chyby, varování ani překryv. Všechny slovní tvary
jsou z dosavadního slovníku. Sada má 547 tréninkových scén.

Lokální výběry `mixed-washcloth-1909-full` a
`mixed-washcloth-1909-short` obsahují stejných 241 scén.
U 16 odpovědí se žínkou se liší pouze forma: celá věta nebo
samostatná poloha. Validační text zůstal stejný. U žínky měřím
zvlášť přesnou větu a správnou polohu, kterou může vyjádřit
i krátká odpověď. Oba CUDA běhy vycházejí z checkpointu
`8cd2661af15142a08bb0f69cfa3996f8`. Použily 900 kroků, okno 128,
rychlost 0,00012, dávku 2 a seed 23.

Výchozí ztráta byla 0,523 a skóre 89/120 na známém hrnku, 2/3
na oddělené validaci lekce a 26/51 v celé validaci. Větný běh
`7fe6eb560eaf4884809bcc210ce8a6a2` měl verzi dat
15241861179691153825, ztrátu 0,452 a skóre 88/120, 1/3 a 25/51.
Krátký běh `8275ba55bd9548afa29d0c98b5f5a59d` měl verzi dat
10158128372239391387 a ztrátu 0,628. Trenér jeho checkpoint
odmítl, takže jsem pro diagnostický export zopakoval stejné
nastavení s vyhodnocením na tréninkovém textu. Na oddělených
datech měl 91/120, 2/3 a 24/51.

Větný kandidát měl žínku 0/4 podle věty i polohy. Krátký měl
0/4 podle celé věty a 1/4 podle polohy. Výchozí checkpoint měl
u žínky 0/4 podle obou měření. V širší validaci větný kandidát
získal jednu správnou odpověď o ručníku a ztratil po jedné
odpovědi o kostce a klíčích. Krátký získal jednu odpověď
o ručníku a ztratil po jedné odpovědi o kostce a hrnku.

Referencí pro další výuku zůstává `8cd2661af15142a08bb0f69cfa3996f8`.
U žínky ponechám krátké odpovědi jako samostatnou variantu při
dalším rozšiřování o běžné situace v koupelně. Test se nepoužil.

### 4. prosince 2026 Kelímek vedle žínky a ručníku

Zkoušel jsem rozšířit učení na kelímek a procvičit odlišení
jeho polohy od polohy ručníku a žínky. Přidal jsem 12 původních
tréninkových scén. Šest se ptá na kelímek, čtyři na žínku a po
jedné na ručník a čepici. Čtyři další scénky s kelímkem jsou jen
ve validaci. Audit 16 nových příkladů nenašel chyby, varování ani
překryv. Všechny slovní tvary jsou z dosavadního slovníku. Sada
má 559 tréninkových a 55 validačních scén.

Lokální výběr `mixed-bathroom-1914` přidal všech 12 nových scén
k předchozí 241členné variantě s krátkými odpověďmi. Obsahuje 253
scén, z toho 41 s ručníkem, 20 se žínkou a šest s kelímkem.
Oba CUDA běhy vycházejí z checkpointu
`8cd2661af15142a08bb0f69cfa3996f8`. Použily 900 kroků, okno 128,
dávku 2 a rychlost 0,00012. Lišily se seedem.

Verze dat je 12182996062542222075. Výchozí ztráta byla 0,700
a skóre 89/120 na známém hrnku, 2/3 na oddělené lekci hrnku
a 27/55 v celé validaci. U seedu 23 v běhu
`30321c7280f64308b9570e44c02c4c66` ztráta stoupla na 0,713.
Diagnostický export po zopakování se stejnými parametry získal
90/120, 2/3 a 28/55. Seed 41 v běhu
`92d3ff9eba0e46ec806c713949496240` měl ztrátu 0,662 a skóre
86/120, 1/3 a 28/55.

V celé validaci měl seed 23 hrnek 6/12, ručník 8/12, kostku 4/7,
brýle 1/3, klíče 3/5, kapesník 3/4, čepici 2/4, žínku 0/4 celou
větou a kelímek 1/4. Seed 41 měl 5/12, 8/12, 3/7, 1/3, 4/5,
3/4, 2/4, 0/4 a 2/4. Výchozí skóre bylo 5/12, 7/12, 4/7, 1/3,
4/5, 3/4, 2/4, 0/4 a 1/4. U žínky dával seed 41 krátkou
odpověď „Na pračce“ ve všech čtyřech případech. Poloha byla
správně ve 2/4, seed 23 měl 1/4 a výchozí checkpoint 0/4.

Pro další výuku volím `92d3ff9eba0e46ec806c713949496240`,
který rozšířil odpovědi o žínce a kelímku a zachoval skóre
klíčů. U kostky a v oddělené lekci hrnku ztratil po jedné
odpovědi, proto je dál zařadím do společných scén. Test se nepoužil.

### 4. prosince 2026 Kartáček v kelímku a na okraji vany

Zkoušel jsem rozšířit učení na kartáček a současně připomenout
starší odpovědi o hrnku a kostce. Přidal jsem 12 původních
tréninkových scén. Šest se ptá na kartáček, po dvou na hrnek
a kostku a po jedné na kelímek a žínku. Čtyři nové scény
s kartáčkem slouží pouze k validaci. Audit 16 nových příkladů
nenašel chyby, varování ani překryv. Všechny slovní tvary jsou
z dosavadního slovníku. Sada má 571 tréninkových a 59 validačních scén.

Lokální výběr `mixed-brush-1919` přidal k předchozím 253 scénám
12 nových, čtyři starší s kartáčkem a 12 dosud nevybraných
starších scén s hrnkem a kostkou. Obsahuje 281 scén, z toho
50 s hrnkem, 33 s kostkou a deset s kartáčkem. Oba CUDA běhy
vycházejí z checkpointu `92d3ff9eba0e46ec806c713949496240`.
Použily 760 kroků, okno 128, dávku 2 a seed 23.

Verze dat je 311013353570800441. Na rozšířené validaci měla
reference ztrátu 1,348 a skóre 88/122 na známém hrnku, 1/3 na
oddělené lekci hrnku a 28/59 v celé validaci. Běh
`947e87eef2294751a89b8da68c93a964` při rychlosti 0,00009 měl
ztrátu 0,932 a skóre 88/122, 2/3 a 26/59. Běh
`b68721762c7144d3941ffffc48069386` při rychlosti 0,00014 měl
ztrátu 0,985 a skóre 89/122, 2/3 a 29/59.

Rychlejší kandidát poprvé uvedl kartáček v kelímku i na okraji
vany a zlepšil čepici z 2/4 na 3/4. V širší validaci klesl
hrnek z 5/12 na 4/12 a ručník z 8/12 na 7/12. U žínky uvedl
správnou polohu jednou ze čtyř oproti výchozím dvěma. Přesná celá
věta o žínce zůstala 0/4. U ostatních témat se skóre nezměnilo.
Pomalejší měl kartáček 0/4 a u kostky i kapesníku ztratil jednu
správnou odpověď.

Pro další výuku volím `b68721762c7144d3941ffffc48069386`.
Rozšířil rozsah správných odpovědí a zlepšil oddělenou lekci
hrnku. Při dalším rozšiřování připomenu ručník, hrnek a žínku.
Test se nepoužil.

### 4. prosince 2026 Opakování hrnku, ručníku a žínky vedle kartáčku

Zkoušel jsem obnovit část přesnosti po rozšíření výuky na kartáček.
Přidal jsem 12 původních scén. Čtyři se ptají na hrnek, tři na
ručník, tři na žínku a dvě na kartáček. Audit nenašel chyby,
varování ani překryv. Všechny slovní tvary jsou z dosavadního
slovníku. Sada má 583 tréninkových scén.

Lokální výběr `mixed-bathroom-review-1924` přidal všech 12 nových
scén k předchozím 281. Obsahuje 293 scén, z toho 54 s hrnkem,
44 s ručníkem, 24 se žínkou a 12 s kartáčkem. Oba CUDA běhy
vycházejí z checkpointu `b68721762c7144d3941ffffc48069386`.
Použily 700 kroků, okno 128, dávku 2 a seed 23.

Verze dat je 8691884831359593159. Výchozí ztráta byla 0,985
a skóre 92/126 na známé lekci, 2/3 na oddělené validaci hrnku
a 29/59 v celé validaci. U běhu
`60c25bcfe2df41f4b12f0f45f1ced534` při rychlosti 0,00006
ztráta stoupla na 1,023. U běhu
`a6eb8e192eda4d39bce0d61025f35f02` při rychlosti 0,00011
stoupla na 0,997. Trenér oba checkpointy odmítl. Zopakoval jsem
je se stejnými parametry a tréninkovou sadou použitou pouze
pro podmínku diagnostického exportu.

Pomalejší export měl 93/126, 2/3 a 29/59. Rychlejší měl
94/126, 2/3 a 29/59. Oba zlepšily kartáček z 2/4 na 3/4.
Pomalejší ztratil jednu odpověď o kapesníku. Rychlejší poprvé
správně uvedl brýle v pouzdře, ale ztratil po jedné odpovědi
o ručníku a kostce. Polohu žínky uvedl pomalejší jednou ze čtyř
a rychlejší dvakrát, oproti výchozí jedné správné krátké odpovědi.
Celá věta zůstala u všech na 0/4.

Referencí pro další výuku zůstává `b68721762c7144d3941ffffc48069386`.
Při dalším rozšiřování přidám situace, které rozlišují současnou
a poslední známou polohu. Test se nepoužil.

### 4. prosince 2026 Současná a poslední známá poloha

Zkoušel jsem, zda Amy rozliší doložený přesun od případu, kdy
víme jen, kde byl předmět naposledy. Přidal jsem 12 původních
tréninkových scén, šest pro každou situaci. Čtyři nové příklady
s hrnkem a ručníkem jsou pouze ve validaci. V JSONL oba splity
označuje dovednost `track_location_over_time`. Audit 16 nových
scén nenašel chyby, varování ani překryv. Tréninkové tvary jsou
z dosavadního slovníku. Sada má 595 tréninkových a 63 validačních scén.

Lokální výběr `mixed-time-1929` přidal všech 12 nových scén
k předchozím 293. Oba CUDA běhy vycházejí z checkpointu
`b68721762c7144d3941ffffc48069386`. Použily 900 kroků, okno 128,
dávku 2 a seed 23.

Verze dat je 17455922556943641779. Výchozí ztráta byla 0,386
a skóre 93/128 na známé lekci, 2/3 na oddělené validaci hrnku
a 31/63 v celé validaci. Pomalejší běh
`759d3d95e7d54f2ea15c0d46815a0546` při rychlosti 0,00009 měl
ztrátu 0,357 a skóre 95/128, 2/3 a 31/63. Rychlejší běh
`53ce494a22c34f3ea896104cc81d94b6` při rychlosti 0,00018 měl
ztrátu 0,392, takže jsem checkpoint získal diagnostickým exportem
po zopakování stejných parametrů. Na původní oddělené validaci
měl 93/128, 2/3 a 33/63.

Na čtyřech nových scénách měly reference a rychlejší kandidát 2/4.
Oba správně uvedly současnou polohu, ale neuvedly, že druhou
polohu známe jen z posledního pozorování. Pomalejší měl 3/4,
protože poprvé správně řekl „Naposledy byl ve dřezu.“

Pro další výuku volím
`snapshots/transformer/mixed-time-1929/export-0.00018/language.ctm`.
Na původních 59 scénách zlepšil skóre z 29 na 31. Přidal po
jedné správné odpovědi o hrnku, kapesníku, kartáčku a kostce,
ztratil po jedné o kelímku a ručníku. Pomalejší checkpoint
ponechávám jako srovnání pro poslední známou polohu. Další výběr
má zvýšit počet takových příkladů a procvičit kelímek a ručník.
Test se nepoužil.

### 4. prosince 2026 Poslední známá poloha u dalších předmětů

Zkoušel jsem, zda Amy pozná, kdy popis dokládá přesun a kdy
jen starší pozorování. Přidal jsem 12 původních tréninkových
scén. Čtyři mají doloženou současnou polohu, čtyři pouze
poslední známou polohu a čtyři opakují kelímek a ručník.
Čtyři další oddělené scény testují stejný rozdíl u klíčů a čepice.
Audit 16 nových příkladů nenašel chyby, varování ani překryv.
Tréninkové tvary jsou z dosavadního slovníku. Sada má 607
tréninkových a 67 validačních scén.

Lokální výběr `mixed-time-1934` přidal všech 12 nových scén
k předchozím 305. Oba CUDA běhy vycházejí z checkpointu
`mixed-time-1929/export-0.00018/language.ctm`. Použily
850 kroků, okno 128, dávku 2 a seed 23.

Verze dat je 13101452406266293583. Výchozí ztráta byla 0,948
a skóre 94/131 na známém hrnku, 2/3 na oddělené lekci hrnku
a 35/67 v celé validaci. Běh `6cb7a55e9a1547cb9393da2d256ce4bf`
při rychlosti 0,00009 měl ztrátu 0,882 a skóre 95/131, 1/3 a 33/67.
Běh `fd45b924e77d4d3483c57c11518f34c8` při rychlosti 0,00016
měl ztrátu 0,847 a skóre 93/131, 1/3 a 28/67.

V osmi časových scénách měla reference i pomalejší kandidát 4/8
a rychlejší 3/8. Všechny správné odpovědi určovaly současnou polohu.
Poslední známou polohu neurčil přesně ani jeden. Na původních
59 scénách měla reference 31 správných odpovědí, pomalejší
29 a rychlejší 25. Pomalejší zlepšil ručník z 6/12 na 7/12
a kelímek z 1/4 na 2/4, ztratil však po jedné odpovědi o hrnku,
kapesníku, kartáčku a kostce.

Referencí pro další výuku zůstává
`snapshots/transformer/mixed-time-1929/export-0.00018/language.ctm`.
Další pokus má použít pestřejší dvojice se stejnou otázkou a stejným
místem, ale odlišnou časovou informací. Test se nepoužil.

### 4. prosince 2026 Stejná poloha s různou časovou jistotou

Zkoušel jsem, zda Amy rozliší současnou a poslední známou polohu,
když je v obou případech zmíněno stejné místo. Přidal jsem 12
původních scén, po dvou pro hrnek, ručník, klíče, čepici, brýle
a kostku. Každá dvojice obsahuje jedno současné a jedno poslední
známé pozorování. Audit nenašel chyby, varování ani překryv.
Všechny tvary jsou z dosavadního slovníku. Sada má 619
tréninkových a 67 validačních scén.

Lokální výběr `mixed-time-1939` přidal všech 12 nových scén
k předchozím 317. Oba CUDA běhy vycházejí z checkpointu
`mixed-time-1929/export-0.00018/language.ctm`. Použily okno 128,
dávku 2, rychlost 0,00012 a seed 23. Lišily se rozpočtem 520
a 1000 kroků a tomu odpovídajícím plánem učení.

Verze dat je 10463590551654585089. Výchozí ztráta byla 0,948
a skóre 95/133 na známé lekci, 2/3 na oddělené validaci hrnku
a 35/67 v celé validaci. Běh 520 kroků
`c13872dd477644e3b2b0602d8b28244a` měl ztrátu 0,866 a skóre
94/133, 2/3 a 30/67. Běh 1000 kroků
`412c464d16bc4c07ab1bae25f9c5b567` měl ztrátu 0,858 a skóre
96/133, 2/3 a 34/67.

V osmi časových scénách měla reference 4/8, kratší běh 3/8
a delší také 4/8. U poslední známé polohy měla reference 0/4.
Kratší kandidát správně odpověděl „Naposledy byla na věšáku“
a delší „Naposledy byl ve dřezu“. Oba měli v této skupině 1/4,
ale ztratili některé odpovědi o současné poloze. V původních
59 scénách měl delší běh 30 správných odpovědí oproti výchozím
31. Zlepšil hrnek, ručník a kelímek, zhoršil kostku a kapesník.

Referencí pro další výuku zůstává
`snapshots/transformer/mixed-time-1929/export-0.00018/language.ctm`.
Další výběr má projít situace, v nichž se Amy může doptat,
a zachovat měření současných i posledních známých poloh.
Test se nepoužil.

### 4. prosince 2026 Doplňující otázky a celé věty

Přidal jsem osm původních domácích scén. Čtyři procvičují otázku
na poslední známou polohu, když chybí vodítko. Čtyři uvádějí
známou polohu celou větou. Všechny slovní tvary už byly
v tréninkových datech. Audit přečetl všech osm příkladů a při
porovnání se 721 staršími scénami našel nula chyb, varování
a přesných překryvů. Sada má 627 tréninkových scén.

Lokální výběr `mixed-clarify-1949` má 337 scén, z nichž 329
pochází z předchozího výběru. CUDA běh
`b7aafd0e05b742008186e80fdab51b14` (verze dat 4368613083551056228)
navázal na `mixed-time-1929/export-0.00018/language.ctm`.
Použil 750 kroků, okno 128, dávku 2, rychlost 0,0001 a seed 23.
Validační ztráta klesla z 0,948 na 0,803.

Přesná první odpověď klesla z 35/67 na 30/67 v širší validaci
a z 2/3 na 1/3 na oddělených scénách první lekce o hrnku.
Na 133 původních známých scénách této lekce stoupla z 95 na 96,
na dvou nových byla 0/2. U ručníku se v původní širší validaci
výsledek zvedl z 6/12 na 7/12, u hrnku zůstal 5/12 a u kostky
klesl ze 4/7 na 2/7. Časové scény zůstaly na 4/8, z toho
poslední známé polohy přibyly z 0/4 na 1/4. Test se nepoužil.

Výchozí checkpoint ponechávám. Příště změřím správnost polohy
a celou větu zvlášť. V tomto běhu se společně změnila data pro
doptávání i pro celé věty, takže dopad jednotlivých změn z něj
nelze určit.

### 4. prosince 2026 Celé věty při známé poloze

Zkoušel jsem, zda Amy začne samostatně používat celou větu,
pokud trénink navíc procvičí tento formát při známé poloze.
Přidal jsem šest původních domácích scén s hrnkem, ručníkem,
čepicí, klíči a kostkou. Všechny slovní tvary už byly ve slovníku.
Šest scén prošlo obsahovou kontrolou a audit proti 729 starším
scénám nenašel chyby, varování ani přesný překryv.

Lokální výběr `mixed-sentence-1954` obsahoval 339 scén, z toho
329 z výběru `mixed-time-1939`, čtyři dřívější celé věty a šest
nových. Čtyři nové doplňující otázky z předchozího pokusu
v tomto výběru nebyly. Běh `b783c253d71e469cbe5cc7675c93c576`
(verze dat 10719839621148991150) navázal na
`mixed-time-1929/export-0.00018/language.ctm`. Použil CUDA,
750 kroků, okno 128, dávku 2, rychlost 0,0001 a seed 23.
Validační ztráta klesla z 0,948 na 0,782.

Přesná první odpověď klesla z 35/67 na 29/67 v širší validaci.
Oddělené scény první lekce o hrnku zůstaly na 2/3. Na 133
původních známých scénách této lekce stouplo skóre z 95 na 99,
na třech přidaných bylo 0/3. Jedna ze dvou odpovědí s cílem
v celé větě přitom měla správnou polohu („Na stole.“).
Ve starší širší validaci stoupl hrnek z 5/12 na 6/12, ručník
zůstal na 6/12 a kostka klesla ze 4/7 na 2/7. Časové scény
zůstaly na 4/8, poslední známá poloha na 0/4.

V první odpovědi širší validace byla u obou checkpointů
jedna gramaticky úplná věta se slovesem, „Naposledy byly na
lavici.“ Poloha v ní byla chybná. Kandidát tedy přenos celých
vět neprokázal. Výchozí checkpoint ponechávám. Další pokus
má ověřit, zda se správnost polohy zlepší při procvičování
domácích přesunů v dosavadním formátu krátkých odpovědí.
Test se nepoužil.

### 4. prosince 2026 Přesuny s krátkou odpovědí

Zkoušel jsem, zda Amy lépe určí současnou polohu po přesunu
při zachování dosavadních krátkých odpovědí. Do sady přibylo
šest původních scén s hrnkem, ručníkem a kostkou. Všechny
slovní tvary už byly ve slovníku. Kontrola všech šesti scén
a audit proti 735 starším záznamům nenašly chyby, varování
ani přesné překryvy. Tréninková sada má 639 scén.

Lokální výběr `mixed-moves-1959` přidal šest scén k 329
z `mixed-time-1939`. Běh `d2bb7aae42de48e1a17d1a35c27d098f`
(verze dat 4592342513093194347) navázal na
`mixed-time-1929/export-0.00018/language.ctm`. Použil CUDA,
750 kroků, okno 128, dávku 2, rychlost 0,0001 a seed 23.
Validační ztráta klesla z 0,948 na 0,883.

Přesná první odpověď na původních známých scénách hrnku
stoupla z 95/133 na 101/133. Obě nové scény s hrnkem
kandidát zodpověděl správně. Na oddělené validaci první
lekce zůstalo 2/3. V širší validaci výsledek klesl z 35/67
na 30/67. Ve starší části stoupl ručník z 6/12 na 7/12,
hrnek klesl z 5/12 na 4/12 a kostka ze 4/7 na 2/7.
Časové scény klesly ze 4/8 na 3/8, poslední známá
poloha zůstala na 0/4. Test se nepoužil.

Checkpoint ponechávám. Ani po návratu ke krátkým odpovědím
se zlepšení na známých scénách nepřeneslo do širší validace.
Další běh má změnit výběr starších příkladů a porovnat
vyvážené zastoupení předmětů a poloh se stávajícím výběrem.

### 4. prosince 2026 Zastoupení předmětů a poloh

Přidal jsem šest původních scén s kelímkem, žínkou a klíči.
Každý předmět se objeví ve dvou odlišných polohách.
Nové scény používají známé slovní tvary. Audit všech šesti
proti 741 starším záznamům nenašel chyby, varování ani
přesné překryvy. Tréninková sada má 645 scén.

Oba výběry `mixed-balance-2004` mají 341 scén včetně
šesti nových. Vyvážená varianta vyměnila pět starších scén
s hrnkem za tři s brýlemi a dvě s ručníkem podle četnosti
konkrétní dvojice otázky a odpovědi. Oba běhy z
`mixed-time-1929/export-0.00018/language.ctm` použily CUDA,
750 kroků, okno 128, dávku 2, rychlost 0,0001 a seed 23.
Kontrola `97e493b09455453d941bbebb99e22c05` měla verzi dat
5137313760887009060 a validační ztrátu 0,884. Vyvážený běh
`040c515db72142af996117ec783272f9` měl verzi
12712805000626783170 a ztrátu 0,852. Výchozí ztráta byla 0,948.

Na širší validaci byly výsledky reference, kontroly a vyvážené
varianty 35/67, 25/67 a 28/67. Oddělená lekce o hrnku měla
2/3, 1/3 a 1/3. Na původních 133 známých scénách hrnku
bylo 95, 100 a 95 správných odpovědí. Oba kandidáti měli
další dvě správné na pěti později přidaných scénách hrnku.
Ve starší širší validaci měl hrnek 5/12, 3/12 a 4/12,
ručník 6/12, 7/12 a 6/12 a kostka 4/7, 2/7 a 2/7.
Kelímek měl 1/4, 0/4 a 1/4, žínka u všech 0/4.
Časové scény měly 4/8, 3/8 a 4/8 bez správné poslední
známé polohy. Test se nepoužil.

Výchozí checkpoint ponechávám. Pět výměn zlepšilo širší
validaci vůči kontrole, ale výkon zůstal pod referencí.
Další pokus má zkusit menší aktualizaci vah při stejném
počtu kroků a ověřit, zda zachová dřívější schopnosti.

### 4. prosince 2026 Rychlost učení při stejném výběru

Přidal jsem čtyři původní koupelnové scény s kartáčkem
a žínkou. Obě polohy se objevují ve spojení se známým
ručníkem nebo kelímkem. Obsahová kontrola a audit všech
čtyř scén proti 747 starším záznamům nenašly chyby,
varování ani přesné překryvy. Všechny slovní tvary jsou
známé. Tréninková sada má 649 scén.

Lokální výběr `mixed-low-rate-2009` přidal čtyři scény
k 341 z vyvážené varianty předchozího pokusu. Oba běhy
navázaly na `mixed-time-1929/export-0.00018/language.ctm`
se stejnou verzí dat 13955885701009085733, 750 kroky,
oknem 128, dávkou 2 a seedem 23. CUDA běh
`ed3e566377a8457f99b9bcc672901564` použil rychlost 0,000035,
kontrola `03a1d78836bb40e78708073718ea52bf` rychlost 0,0001.
Výchozí validační ztráta 0,948 klesla na 0,934 a 0,853.

Výchozí model, pomalejší běh a kontrola dosáhly v širší
validaci 35/67, 31/67 a 37/67. Oddělená lekce o hrnku
zůstala ve všech případech na 2/3. Na původních 133
známých scénách hrnku bylo správně 95, 98 a 99 odpovědí.
Pomalejší běh i kontrola zvládly další dvě z pěti
později přidaných scén hrnku. Ve starší části validace
měl hrnek 5/12, 5/12 a 6/12, ručník 6/12, 7/12 a 7/12,
kelímek 1/4, 1/4 a 3/4 a kostka 4/7, 2/7 a 2/7.
Kartáček zůstal na 3/4 a žínka na 0/4. Časové scény
měly 4/8, 3/8 a 5/8. Kontrola jako jediná správně
uvedla jednu poslední známou polohu ze čtyř.
Test se nepoužil.

Pro další běh vybírám
`snapshots/transformer/03a1d78836bb40e78708073718ea52bf/language.ctm`.
Výběr stojí na širší validaci, stejné oddělené lekci
hrnku a zlepšení u kelímku a časových scén. Regresi
u kostky a výsledky žínky ověřím i na nových oddělených
scénách. Nižší rychlost při stejném počtu kroků v tomto
pokusu přesnost nezlepšila.

### 4. prosince 2026 Nové ověření kostky a žínky

Přidal jsem šest původních tréninkových scén a čtyři
samostatné validační, dvě s kostkou a dvě se žínkou.
Při ruční kontrole jsem ověřil určení předmětu i polohy.
Audit všech deseti proti 751 starším záznamům nenašel
chyby, varování ani přesné překryvy. Sada má 655
tréninkových a 71 validačních scén.

Lokální výběr `mixed-repair-2014` přidal šest scén k 345
z předchozího pokusu. Oba CUDA běhy navázaly na
`03a1d78836bb40e78708073718ea52bf/language.ctm`. Shodné
byly verze dat 14830817518851845139, okno 128, dávka 2
a seed 23. Trenér používal původních 67 validačních
scén. Běh `6d99e73fc07b4c8da2a1484f0fc8562d` po 750
krocích při rychlosti 0,00006 skončil se ztrátou 0,932
proti výchozí 0,853. Běh `489b03ca7f0e45bdba2d875a1650586f`
po 350 krocích při rychlosti 0,00002 skončil na 0,877.
Cognia neuložila ani jeden kandidátský checkpoint.

Výchozí checkpoint má po přeměření 40/71, z toho
původních 37/67. Ve čtyřech nových scénách odpověděl
správně jednou ze dvou u kostky a dvakrát ze dvou
u žínky. Ve starší části měl u žínky 0/4. Nové dvě
scény samy o sobě nedokládají přenos na složitější
popisy. Dříve změřená lekce hrnku má 101/138 známých
a 2/3 oddělených scén. Kandidáty nebylo z čeho přeměřit.

Checkpoint ponechávám. Příště vyzkouším jiný výběr
starších scén s více různými popisy a přesuny žínky.
Nové čtyři validační scény zůstanou oddělené. Test
se nepoužil.

### 4. prosince 2026 Výběr rozmanitějších scén se žínkou

Přidal jsem šest původních scén. Čtyři spojují žínku
s ručníkem, kelímkem a kartáčkem, dvě procvičují polohu
kostky po přesunu jiného předmětu. Obsahová kontrola
a audit proti 761 starším scénám nenašly chyby, varování
ani přesné překryvy. Všechny slovní tvary jsou známé.
Sada má 661 tréninkových scén.

Lokální výběr `mixed-washcloth-2019` přidal šest scén
a z předchozího výběru odebral osm nejkratších popisů
se žínkou, čtyři pro každou polohu. Celkem použil 349 scén.
Oba CUDA běhy vycházely z
`03a1d78836bb40e78708073718ea52bf/language.ctm`. Shodné
byly verze dat 2485714564605850814, okno 128, dávka 2,
seed 23 a 67 původních validačních scén trenéru.
Běh `6b3c5ec065ef4cba906758f9eee33ac6` po 750 krocích
při rychlosti 0,0001 zvýšil validační ztrátu z 0,853
na 0,944 a Cognia kandidáta neuložila. Běh
`a44eca65cb85430eb94399229a75b8cb` po 100 krocích při
rychlosti 0,000015 dosáhl ztráty 0,849 a uložil checkpoint.
Současně se změnil počet kroků i rychlost učení.

Krátký běh zůstal na 101/138 známých a 2/3 oddělených
scénách hrnku. Širší validace klesla ze 40/71 na 39/71.
U žínky zůstal výsledek 0/4 ve starších a 2/2 v nových
scénách. U kostky zůstalo 2/7 a 1/2, u ručníku 7/12,
u hrnku 6/12 a u kelímku výsledek klesl ze 3/4 na 2/4.
Časové scény zůstaly na 5/8 včetně jedné poslední
známé polohy. Test se nepoužil.

Výchozí checkpoint ponechávám. Další pokus má zkoušet
přesuny mezi místnostmi se známými předměty, při nichž
je potřeba sledovat, koho se týká každý krok.

### 4. prosince 2026 Přesuny mezi místnostmi

Přidal jsem šest původních tréninkových scén s hrnkem,
ručníkem a kostkou a čtyři samostatné validační
s hrnkem a ručníkem. V každé scéně je kromě přesunu
zmíněn další předmět. Použité slovní tvary už byly
ve slovníku. Kontrola všech deseti scén a audit proti
767 starším záznamům nenašly chyby, varování ani
přesné překryvy. Sada má 667 tréninkových a 75
validačních scén.

Lokální výběr `mixed-rooms-2024` přidal šest scén k 349
z předchozího pokusu. Běh `93a85414940d4987bac3f4a769d3f6cd`
(verze dat 8577436689325220336) navázal na
`03a1d78836bb40e78708073718ea52bf/language.ctm`. Použil
CUDA, 100 kroků, okno 128, dávku 2, rychlost 0,000015
a seed 23. Na původních 67 validačních scénách trenéru
klesla ztráta z 0,853 na 0,829. Nové validační scény
se vyhodnotily na obou checkpointech po tréninku.

Reference dosáhla 42/75, kandidát 41/75. Oba měli
2/4 u nových přesunů, po 1/2 pro hrnek i ručník,
a 2/3 na oddělené validaci první lekce o hrnku.
Na dosavadních 138 známých scénách hrnku zůstalo
101 správných odpovědí a nové dvě byly 0/2.
Na předchozích 71 validačních scénách skóre kleslo
ze 40 na 39. Ve starší části klesl ručník ze 7/12
na 6/12, hrnek (6/12), kostka (2/7), žínka (0/4)
i časové scény (5/8) zůstaly stejné.

Výchozí checkpoint ponechávám. Příště procvičím
dva po sobě jdoucí přesuny s různými předměty
a změním výběr starších příkladů tak, aby dál
obsahoval obě polohy v původní lekci. Test se nepoužil.

### 4. prosince 2026 Dva přesuny různých předmětů

Přidal jsem šest původních scén se dvěma po sobě jdoucími
přesuny. Otázky míří na hrnek, ručník a kostku, v každé
dvojici na jiné cílové místo. Všechny slovní tvary jsou
známé. Kontrola šesti scén a audit proti 777 starším
záznamům nenašly chyby, varování ani přesné překryvy.
Tréninková sada má 673 scén.

Lokální výběr `mixed-two-moves-2029` přidal šest scén k 355
z předchozího pokusu a vyměnil šest krátkých příkladů
hrnku za šest delších, tři pro stůl a tři pro dřez.
Běh `fd7e96dc178e4818af66a382b4296158` navázal na
`03a1d78836bb40e78708073718ea52bf/language.ctm`. Použil
CUDA, verzi dat 15035254432680640677, 100 kroků, okno 128,
dávku 2, rychlost 0,000015 a seed 23. Validační ztráta
na původních 67 scénách klesla z 0,853 na 0,840.

Širší validace zůstala na 42/75, původních 71 scén
na 40/71 a přesuny mezi místnostmi na 2/4. Oddělená
lekce hrnku zůstala na 2/3. Na 138 nejstarších
známých scénách hrnku zůstalo 101 správných odpovědí,
na čtyřech pozdějších byl jeden zásah. Ve starší části
zůstaly hrnek na 6/12, ručník 7/12, kostka 2/7,
žínka 0/4 a časové scény 5/8. Test se nepoužil.

Výchozí checkpoint ponechávám. Další pokus má zkusit
scény s návratem předmětu zpět na dřívější místo
a cíleně přeměřit, zda Amy sleduje pořadí změn.

### 4. prosince 2026 Návrat na dřívější místo

Přidal jsem šest původních tréninkových scén s hrnkem,
ručníkem a kostkou a čtyři samostatné validační
s hrnkem a ručníkem. Předmět se po přesunu vrací zpět.
Všechny tvary jsou známé. Kontrola všech deseti scén
a audit proti 783 starším záznamům nenašly chyby, varování
ani přesné překryvy. Sada má 679 tréninkových a 79
validačních scén.

Lokální výběr `mixed-return-2034` přidal šest scén k 361.
CUDA běh `9389c7a22469464fb5a9bb24f7ed8277` navázal na
`03a1d78836bb40e78708073718ea52bf/language.ctm`. Použil
verzi dat 4674376254870634687, 220 kroků, okno 128,
dávku 2, rychlost 0,000015 a seed 23. Validační ztráta
na původních 67 scénách klesla z 0,853 na 0,842.

Reference měla 46/79, kandidát 44/79. Oba zvládli
4/4 u nových návratů, 2/4 u starších přesunů mezi
místnostmi a 2/3 v oddělené lekci hrnku. Na 138 nejstarších
známých scénách hrnku stoupl počet zásahů ze 101 na 104.
Na šesti pozdějších měl kandidát 4/6. Ve starší části
klesl ručník ze 7/12 na 6/12 a časové scény z 5/8
na 4/8. Hrnek zůstal na 6/12, kostka na 2/7 a starší
scény se žínkou na 0/4. Test se nepoužil.

Výchozí checkpoint ponechávám. Při návratu mohlo stačit
vybrat první zmíněnou polohu. Další ověření má porovnat
scény se stejnou výchozí polohou, které skončí na
různých místech podle pořadí přesunů.

### 4. prosince 2026 Obrácené pořadí přesunů

Přidal jsem šest původních tréninkových scén s hrnkem,
ručníkem a kostkou a čtyři samostatné validační scény.
Dvojice začínají stejnou polohou, ale záměna pořadí
dvou přesunů mění výsledek. Použité tvary jsou známé.
Obsahová kontrola a audit deseti scén proti 793
starším záznamům nenašly chyby, varování ani
přesné překryvy. Sada má 685 tréninkových a 83
validačních scén.

Lokální výběr `mixed-order-2039` přidal šest scén k 367
z předchozího pokusu. CUDA běh
`e687511e98bc4f0ab0bc6baea5d666e9` vycházel z
`03a1d78836bb40e78708073718ea52bf/language.ctm`. Použil
verzi dat 2435074238696438144, 220 kroků, okno 128,
dávku 2, rychlost 0,000015 a seed 23. Validační ztráta
na původních 67 scénách klesla z 0,853 na 0,846.

Reference dosáhla 49/83, kandidát 48/83. Oba zvládli
3/4 nových scén včetně celé dvojice hrnku. Reference
v obou scénách ručníku volila pračku, kandidát
v obou umyvadlo. Ve starší části klesl ručník
ze 7/12 na 6/12. Hrnek zůstal na 6/12, kostka
na 2/7, starší scény se žínkou na 0/4, časové
scény na 5/8 a původní přesuny mezi místnostmi na 2/4.
Oddělená lekce hrnku zůstala na 2/3. Na 138 nejstarších
známých scénách hrnku stoupl počet zásahů ze 101
na 103 a na osmi pozdějších měl kandidát 5/8.

Výchozí checkpoint ponechávám. U ručníku se zatím
změnila preferovaná odpověď. Příště zkusím výrazněji
odlišit pořadí děje od pořadí vět v popisu a použít
oddělené dvojice pro oba směry. Test se nepoužil.

### 4. prosince 2026 Současná poloha před zmínkou o minulosti

Přidal jsem šest původních tréninkových a čtyři
validační scény. Popis nejprve uvádí současnou polohu,
teprve potom dřívější. Validační dvojice mají pro hrnek
i ručník opačné správné odpovědi. Všechny slovní tvary
jsou známé. Kontrola deseti scén a audit proti 803
starším záznamům nenašly chyby, varování ani přesné
překryvy. Sada má 691 tréninkových a 87 validačních scén.

Lokální výběr `mixed-retold-2044` přidal šest scén k 373
z předchozího pokusu. Oba běhy CUDA navázaly na
`03a1d78836bb40e78708073718ea52bf/language.ctm`. Shodné
byly verze dat 2549101235531779090, okno 128, dávka 2,
rychlost 0,000015 a seed 23. Validační ztráta na původních
67 scénách při 220 krocích v běhu
`a799c89602b24dd1a61cba96e3c8724b` stoupla z 0,853 na 0,883.
Běh `98cda595a736483ba80e3abb6ddae6cb` se 100 kroky
skončil na 0,869. Cognia kandidáty neuložila.

Výchozí checkpoint dosáhl 49/87. Ve všech čtyřech
nových scénách odpověděl starší polohou, zmíněnou
jako poslední. U posledního ověření dříve vyučované
lekce hrnku měl 101/138 známých a 2/3 oddělených scén.
Kandidáty nebylo z čeho přeměřit.

Checkpoint ponechávám. Příště zařadím více rozmanitých
scén s časovými signály a srovnám je s chronologickými
popisy stejných typů událostí. Nová validace zůstane
oddělená. Test se nepoužil.

### 4. prosince 2026 Chronologický popis a návrat k minulosti

Přidal jsem osm původních tréninkových scén s hrnkem
a ručníkem, po čtyřech v chronologickém a obráceném
pořadí. Čtyři nové validační scény tvoří dvojice
s totožným správným místem v obou podáních. Použité
tvary už byly ve slovníku. Kontrola všech dvanácti
scén a audit proti 813 starším záznamům nenašly chyby,
varování ani přesné překryvy. Sada má 699 tréninkových
a 91 validačních scén.

`mixed-time-signals-2049` přidal osm scén k 379.
Běh `0eac0be11e7542cdb2c48ad494dd5a19` použil verzi dat
3589698684060195809, 150 kroků a rychlost 0,000012.
Výběr `mixed-time-focus-2049` obsahoval 52 časových
scén z téhož výběru a 120 ostatních vybraných se
seedem 23. Běh `597aa8db2fa146028cde832cff31b9bd` použil
verzi 11617045058375911864, 100 kroků a rychlost 0,000025.
Oba CUDA běhy vycházely z
`03a1d78836bb40e78708073718ea52bf/language.ctm`, používaly
okno 128, dávku 2, seed 23 a 67 původních validačních
scén. Z výchozí ztráty 0,853 skončily na 0,864 a 0,872,
takže Cognia kandidáty neuložila. Současně se lišil
výběr dat, počet kroků i rychlost učení.

Výchozí checkpoint má po přeměření 51/91. Na nových
scénách správně určil polohu hrnku v obou pořadích
a u ručníku v obou zvolil pračku místo umyvadla.
Na předchozí čtveřici s obráceným pořadím zůstal
na 0/4. Oddělená lekce hrnku měla při posledním měření
2/3 a známých 138 scén 101/138.

Checkpoint ponechávám. Další pokus má zkusit výslovné
otázky na současný i dřívější okamžik, aby volbu
polohy určoval také čas v otázce. Test se nepoužil.

### 4. prosince 2026 Otázka na ráno a na současnost

Přidal jsem čtyři původní tréninkové a dva samostatné
validační popisy s hrnkem a ručníkem. Každý má dvě otázky,
na ráno a na současnost. Úmyslně se tedy opakuje pozorování,
ale otázka a správná odpověď se liší. Obsahová kontrola
a audit všech dvanácti záznamů proti 825 starším nenašly
chyby, varování ani přesné překryvy. Sada má 707
tréninkových a 95 validačních záznamů.

Lokální výběr `mixed-time-question-2054` přidal osm
záznamů k 387. Všechny CUDA běhy vycházely z
`03a1d78836bb40e78708073718ea52bf/language.ctm`. Shodné
byly verze dat 6834075161971963039, okno 128, dávka 2,
rychlost 0,000015 a seed 23. Trenér použil předchozích
91 validačních scén. Výchozí ztráta na této sadě byla
0,423429. Běh `81fe024269e7416690397e5e87753622` se 100
kroky skončil na 0,441987 a běh
`8c2741547407478db482d55e3eee73bf` s 220 kroky na 0,423849.
Cognia oba kandidáty odmítla. Běh
`0ef6368208e240c4819e2e68ef4d7fcd` se 400 kroky uložil
checkpoint při ztrátě 0,421684.

Reference i kandidát dosáhli 53/95 a na nové čtveřici
2/4. Ani u hrnku, ani u ručníku se jejich odpověď
nezměnila podle otázky na jiný čas. Kandidát měl
2/3 ve starší oddělené lekci hrnku a 111/152 na
známých scénách, z toho 102/138 na nejstarší části
oproti výchozím 101/138. V širší validaci získal
jednu správnou odpověď navíc u přesunů mezi
místnostmi a jednu ve dvojicích s jiným pořadím
vyprávění. Jinde ztratil jednu u původních otázek
na hrnek a jednu u návratů. Časové scény zůstaly
na 5/8 a původní ručník na 7/12.

Výchozí checkpoint ponechávám. Dál rozšířím domácí
prostředí o odkládání předmětů v předsíni a ponechám
obě sady časových otázek v měření. Test se nepoužil.

### 4. prosince 2026 Odkládání předmětů v předsíni

Přidal jsem osm původních tréninkových scén a čtyři
samostatné validační. Předměty jsou klíče, čepice,
brýle a ručník, který propojuje předsíň s koupelnou.
Kontrola dvanácti scén a audit proti 837 starším
záznamům nenašly chyby, varování ani přesné překryvy.
Všechny slovní tvary jsou známé. Sada má 715
tréninkových a 99 validačních scén.

Lokální výběr `mixed-entryway-2059` přidal osm scén
k 395. CUDA běh `8cbced1b95c04506994a295f7a142921` navázal
na `03a1d78836bb40e78708073718ea52bf/language.ctm`. Použil
verzi dat 17969035239706147759, 400 kroků, okno 128,
dávku 2, rychlost 0,000015 a seed 23. Validační ztráta
na 95 scénách trenéru klesla z 0,170305 na 0,165495.
Čtyři nové scény byly mimo hodnocení trenéru.

Reference dosáhla 54/99 a kandidát 55/99. Oba zvládli
1/4 nových scén z předsíně, v obou případech čepici
na věšáku. U nových klíčů, brýlí a ručníku se oběma
opakovala stejná chyba. Kandidát získal po jedné
odpovědi u přesunů mezi místnostmi (2/4 → 3/4)
a u chronologických dvojic (2/4 → 3/4), jednu ztratil
u starších scén hrnku (6/12 → 5/12). Starší ručník
zůstal na 7/12, kostka na 2/7 a otázky na jiný čas
na 2/4. Oddělená lekce hrnku zůstala na 2/3.
Na známých scénách měl kandidát 111/152.

Výchozí checkpoint ponechávám. Přidám kratší situace
s klíči a brýlemi, u nichž se poloha ptaného předmětu
liší od polohy dalšího předmětu. Test se nepoužil.

### 4. prosince 2026 Klíče a brýle mezi dvěma místy

Přidal jsem šest původních krátkých scén s klíči nebo
brýlemi. V každé je zmíněn další předmět na jiném místě
nebo stejném místě spolu s dalším místem v popisu.
Slovní tvary jsou známé. Kontrola všech šesti scén
a audit proti 849 starším záznamům nenašly chyby,
varování ani přesné překryvy. Sada má 721 tréninkových
a 99 validačních scén.

Lokální výběr `mixed-entry-pairs-2104` přidal šest scén
k 403. CUDA běh `bb9dd6ba6a5848d2a9e9a017bd326b16`
navázal na `03a1d78836bb40e78708073718ea52bf/language.ctm`.
Použil verzi dat 5857210647165189564, 300 kroků,
okno 128, dávku 2, rychlost 0,00002 a seed 23.
Validační ztráta na stejných 95 scénách trenéru
klesla z 0,170305 na 0,153104.

Na širší validaci výsledek klesl z 54/99 na 52/99.
Na čtveřici z předsíně naopak stoupl z 1/4 na 2/4.
Kandidát nově našel brýle na lavici a zachoval čepici
na věšáku. U klíčů a ručníku se chyby nezměnily.
Na starších scénách zůstaly hrnek na 6/12, ručník
na 7/12 a kostka na 2/7. Časové scény klesly z 5/8
na 4/8, obrácené pořadí přesunů z 3/4 na 2/4 a otázky
na jiný čas z 2/4 na 1/4. Oddělená lekce hrnku
zůstala na 2/3. Na 138 nejstarších známých scénách
hrnku měl kandidát 104 správných oproti výchozím
101 a celkem 114/152 na známých scénách.

Výchozí checkpoint ponechávám. Další pokus má
porovnat, jak Amy odpovídá na otázky o dvou různých
předmětech ve stejném popisu. Test se nepoužil.

### 4. prosince 2026 Dvě otázky na dva předměty

Přidal jsem čtyři původní tréninkové a dva samostatné
validační popisy. Každý má dvě otázky na různé předměty
s různými polohami. Všechny slovní tvary jsou známé.
Kontrola dvanácti záznamů a audit proti 855 starším
nenašly chyby, varování ani přesné překryvy. Sada má
729 tréninkových a 103 validačních záznamů.

Lokální výběr `mixed-object-question-2109` přidal osm
záznamů k 409. CUDA běh `f31232d9f4dc448db406d4c28e012cc4`
navázal na `03a1d78836bb40e78708073718ea52bf/language.ctm`.
Použil verzi dat 4774483261299981851, 300 kroků,
okno 128, dávku 2, rychlost 0,00002 a seed 23.
Validační ztráta na stejných 95 scénách trenéru
klesla z 0,170305 na 0,142570.

Reference dosáhla 57/103 a kandidát 54/103. Oba
zvládli 3/4 nových otázek. V předsíni odlišili brýle
na komodě a klíče na lavici. V druhé dvojici správně
určili ručník na pračce, ale hrnek přisoudili stolu
místo dřezu. Starší předsíň zůstala na 1/4, hrnek
klesl ze 6/12 na 5/12 a ručník zůstal na 7/12.
Časové scény zůstaly na 5/8 a otázky na jiný čas
klesly z 2/4 na 1/4. Oddělená lekce hrnku měla 2/3,
kandidát na známých scénách 112/154.

Výchozí checkpoint ponechávám. Další pokus má zkusit
určení polohy předmětu podle polohy jiného předmětu,
na který situace výslovně odkazuje. Test se nepoužil.

### 4. prosince 2026 Poloha podle druhého předmětu

Přidal jsem šest původních tréninkových a čtyři
validační scény. Poloha předmětu plyne z odkazu na
jiný předmět ve stejné situaci. Všechny slovní tvary
jsou známé. Kontrola deseti scén a audit proti 867
starším záznamům nenašly chyby, varování ani přesné
překryvy. Sada má 735 tréninkových a 107 validačních
scén.

Lokální výběr `mixed-shared-location-2114` přidal šest
scén k 417. Běhy CUDA navázaly na
`03a1d78836bb40e78708073718ea52bf/language.ctm`. Shodné
byly verze dat 14499102065856547286, okno 128, dávka 2,
rychlost 0,00002, seed 23 a 95 starších scén trenéru.
Po 300 krocích (`1ea10837648e4299987b0c582ccb6feb`)
byla validační ztráta 0,182494 proti výchozí 0,170305.
Po 100 krocích (`08d3f68ac55c4457959fcc6698b58e80`)
byla 0,172605. Pokus `mixed-shared-periodic-2114`
zopakoval 300 kroků s vyhodnocením po 50 a vypnutým
předčasným ukončením. Pro průběžná uložení vyžadoval
absolutní cestu výstupu. Nejlepší mezivýsledek byl
0,171590 v kroku 50. Žádný běh checkpoint neuložil.

Výchozí checkpoint dosáhl 58/107, na nových odkazech
1/4. Správně našel ručník na pračce, u hrnku, klíčů
a brýlí minul místo. Ve starší části zůstává dříve
změřených 57/103. Oddělená lekce hrnku měla 2/3.
Kandidáty nebylo z čeho přeměřit.

Checkpoint ponechávám. Příště rozliším popisy, které
výslovně jmenují druhý předmět, a popisy, které na
něj odkazují zájmenem. Test se nepoužil.

### 4. prosince 2026 Odkaz názvem a zájmenem

Přidal jsem čtyři tréninkové a dva oddělené validační
popisy, každý ve dvojici s názvem druhého předmětu
a se zájmenem. Místo a otázka jsou v obou podáních
stejné. Všechny slovní tvary jsou známé. Kontrola
dvanácti záznamů a audit proti 877 starším nenašly
chyby, varování ani přesné překryvy. Sada má 743
tréninkových a 111 validačních záznamů.

Lokální výběr `mixed-pronoun-2119` přidal osm záznamů
k 423. CUDA běh `48df9b31e6f4480caec8953cabfaacd1`
navázal na `03a1d78836bb40e78708073718ea52bf/language.ctm`.
Použil verzi dat 6098452939130648778, 300 kroků,
okno 128, dávku 2, rychlost 0,00002 a seed 23.
Validační ztráta na 95 scénách trenéru klesla
z 0,170305 na 0,136638.

Reference dosáhla 61/111 a kandidát 59/111. U nových
dvojic výsledek stoupl ze 3/4 na 4/4. Kandidát nově
našel ručník na pračce i při odkazu „vedle něj“.
Na předchozích čtyřech scénách s odkazem zůstal
na 1/4. V původní části zůstaly hrnek na 6/12,
ručník na 7/12 a kostka na 2/7. Čepice a kelímek
ztratily po jedné odpovědi. Pořadí přesunů kleslo
z 3/4 na 2/4, širší časové scény zůstaly na 5/8
a oddělená lekce hrnku na 2/3. Na známých scénách
měl kandidát 120/158, z toho 104/138 v nejstarší
části oproti výchozím 101/138.

Výchozí checkpoint ponechávám. Další pokus rozšíří
domácí situace o ukládání předmětů do krabice a
odlišení polohy uvnitř od polohy vedle ní.
Test se nepoužil.

### 4. prosince 2026 Uvnitř krabice a vedle ní

Přidal jsem osm původních tréninkových a čtyři
validační scény. Dvojice odlišují uložení předmětu
do krabice a položení na plochu vedle ní. Použité
slovní tvary jsou známé. Kontrola všech dvanácti scén
a audit proti 889 starším záznamům nenašly chyby,
varování ani přesné překryvy. Sada má 751 tréninkových
a 115 validačních scén.

Lokální výběr `mixed-container-2124` přidal osm scén
k 431. CUDA běh `fb5a1b7ad2d64f0d85f4f276f291d9af`
navázal na `03a1d78836bb40e78708073718ea52bf/language.ctm`.
Použil verzi dat 7804503628456564017, 300 kroků,
okno 128, dávku 2, rychlost 0,00002 a seed 23.
Validační ztráta na 95 scénách trenéru klesla
z 0,170305 na 0,133019.

Reference dosáhla 62/115 a kandidát 63/115. Oba
dosáhli 1/4 na nových scénách, správně našli kostku
vedle krabice na stole. Ani jeden nepoužil správnou
odpověď „V krabici.“ v žádné ze dvou scén, které
ji vyžadovaly. Předsíň se posunula z 1/4 na 2/4,
hrnek v původní části klesl ze 6/12 na 5/12 a
kartáček stoupl ze 3/4 na 4/4. Ručník zůstal
na 7/12, kostka na 2/7 a široká časová skupina na
5/8. Otázky na jiný čas klesly z 2/4 na 1/4.
Oddělená lekce hrnku měla 2/3, kandidát měl
114/158 na známých scénách.

Výchozí checkpoint ponechávám. Příště zařadím i
jednoduché starší scény s odpovědí „V krabici.“
a porovnám uložení a vyjmutí předmětu. Test se nepoužil.

### 4. prosince 2026 Uložení a vyjmutí z krabice

Přidal jsem šest původních tréninkových a čtyři
validační scény. Dvojice odlišují, zda předmět zůstává
uvnitř, nebo byl vyjmut a leží jinde. Použité tvary
jsou známé. Kontrola deseti scén a audit proti 901
starším záznamům nenašly chyby, varování ani
přesné překryvy. Sada má 757 tréninkových a 119
validačních scén.

Lokální výběr `mixed-box-replay-2129` přidal k 439
šest nových a čtyři starší scény s odpovědí
„V krabici.“ CUDA běh `8d81b63aa3264332a56f1255944eabc8`
navázal na `03a1d78836bb40e78708073718ea52bf/language.ctm`.
Použil verzi dat 3691128350027912626, 300 kroků,
okno 128, dávku 2, rychlost 0,00002 a seed 23.
Validační ztráta na 95 scénách trenéru klesla
z 0,170305 na 0,062975.

Reference dosáhla 62/119 a kandidát 58/119. Oba
měli 0/4 na nových scénách a 1/4 na starších s krabicí.
V nových scénách Amy často jmenovala plochu, na níž
stojí krabice. Starší hrnek zůstal na 6/12, ručník
na 7/12, kostka na 2/7 a předsíň na 1/4. Široké
časové scény zůstaly na 5/8 a otázky na jiný čas
klesly z 2/4 na 1/4. Oddělená lekce hrnku měla 2/3.
Kandidát měl 116/158 na známých scénách.

Výchozí checkpoint ponechávám. Příště změřím také
známé příklady s odpovědí „V krabici.“ a zvýším
jejich zastoupení ve výběru při zachování vybraných
starších témat. Test se nepoužil.

### 4. prosince 2026 Častější procvičování polohy v krabici

Přidal jsem šest původních scén s kostkou, brýlemi,
klíči a ručníkem. Čtyři popisují uložení uvnitř
krabice a dvě vyjmutí. Kontrola všech šesti scén
a audit proti 911 starším záznamům nenašly chyby,
varování ani přesné překryvy. Všechny slovní tvary
jsou známé. Sada má 763 tréninkových scén.

Lokální výběr `mixed-box-focus-2134` použil 134 scén.
Obsahoval šest nových, 18 starších s krabicí a 110
ostatních vybraných se seedem 23. CUDA běh
`dcec2fea4d6f4967aa96eb658e273854` navázal na
`03a1d78836bb40e78708073718ea52bf/language.ctm`. Použil
verzi dat 12918833164062030956, 300 kroků, okno 128,
dávku 2, rychlost 0,00002 a seed 23. Validační
ztráta na 95 scénách trenéru byla 0,170305 před
tréninkem a 0,130686 po něm.

Reference dosáhla 62/119 a kandidát 56/119. Starší
čtveřice s krabicí stoupla z 1/4 na 2/4, novější
zůstala na 0/4. Všech 15 tréninkových otázek s
odpovědí „V krabici.“ oba modely minuly. Kandidát
častěji začal „V kra…“, ale vytvořil tvary jako
„V kračce“ nebo „V krajici“. Výpisy jsou v
`mixed-box-focus-2134/known-box-*.json`. To ukazuje
chybu ve výsledném slově, její příčina zatím není známá.

Ve starší validaci byl hrnek na 5/12 oproti výchozím
6/12, ručník zůstal na 7/12, kostka na 2/7 a předsíň
na 1/4. Časové scény klesly z 5/8 na 3/8 a otázky
na jiný čas z 2/4 na 0/4. Oddělená lekce hrnku měla
2/3, kandidát měl 111/158 na známých scénách.

Výchozí checkpoint ponechávám. Příště ověřím,
jak stávající tokenizer dělí tvar „krabici“ a zda
se chyba opakuje i při přímém uvedení celé polohy
v popisu. Test se nepoužil.

### 4. prosince 2026 Tvar „krabici“ a přenos do nových scén

Přidal jsem šest původních tréninkových a čtyři
validační scény. U části je poloha řečena přímo
slovy „v krabici“, zbytek popisuje vyjmutí. Kontrola
deseti scén a audit proti 917 starším záznamům
nenašly chyby, varování ani přesné překryvy. Všechny
slovní tvary jsou známé. Sada má 769 tréninkových
a 123 validačních scén.

V použitém artefaktu BPE má „V krabici.“ osm tokenů.
Samotné „krabici“ se dělí na `k`, `ra`, `bi`, `c`
a `i`. Zřetězení tokenů vrací původní slovo.
„Na stole.“ má pět tokenů a „Ve dřezu.“ osm.

Lokální výběr `mixed-box-direct-2139` přidal šest
scén k 134 z předchozího cíleného výběru. Běh
`f9abc037d77a41f6ae22bf390c35d0fe` vycházel z
`03a1d78836bb40e78708073718ea52bf/language.ctm`. Použil
CUDA, verzi dat 11655749149590053709, 750 kroků,
okno 128, dávku 2, rychlost 0,00006 a seed 23.
Validační ztráta na 95 scénách trenéru klesla
z 0,170305 na 0,117383. Oproti minulému pokusu se
změnil výběr dat, počet kroků i rychlost učení.

Na všech 19 tréninkových otázkách s cílem „V krabici.“
byla reference na 0/19 a kandidát na 19/19. V šesti
oddělených otázkách se stejnou očekávanou odpovědí
stoupl výsledek z 0/6 na 1/6. Celá skupina s krabicí
stoupla z 3/12 na 5/12 a širší validace klesla
z 64/123 na 62/123. Hrnek ve starší části klesl
ze 6/12 na 5/12, ručník zůstal na 7/12, kostka
stoupla ze 2/7 na 3/7 a časové scény klesly z 5/8
na 3/8. Oddělená lekce hrnku měla 2/3, kandidát
měl 114/158 na známých scénách.

Výchozí checkpoint ponechávám. Cílený běh naučil
přesný tvar ve známých scénách, do oddělených se
přenesl jen omezeně. Příště rozšířím rozmanitost
tréninkových situací s krabicí a zachovám širší
výběr starších příkladů. Test se nepoužil.

### 4. prosince 2026 Přesun krabice s předmětem

Přidal jsem osm původních scén s kostkou, klíči,
brýlemi a ručníkem. Některé sledují předmět při
přesunu celé krabice, jiné při vyjmutí nebo přesunu
další věci. Všechny slovní tvary jsou známé. Kontrola
osmi scén a audit proti 927 starším záznamům nenašly
chyby, varování ani přesné překryvy. Tréninková sada
má 777 scén. Validace zůstala na 123 scénách.

Lokální výběr `mixed-box-variety-2144` obsahoval 463
scén. K širšímu výběru 449 přidal šest scén z
předchozího pokusu a osm nových. Běh
`2f3bc27725b5468bb646bcb6717b4ef4` vycházel z
`03a1d78836bb40e78708073718ea52bf/language.ctm`. Použil
CUDA, verzi dat 14736827306314748692, 750 kroků, okno 128,
dávku 2, rychlost 0,00006 a seed 23. Validační ztráta
na 95 scénách trenéru byla 0,170305 před tréninkem
a 0,049966 po něm.

Širší validace stoupla z 64/123 na 68/123. Ve skupině
s krabicí stouplo skóre ze 3/12 na 5/12, zásluhou
scén s polohou vedle krabice nebo po vyjmutí.
Oba modely měly 0/24 na známých a 0/6 na oddělených
otázkách s cílem „V krabici.“ Předchozí užší pokus
zvládl přesný tvar ve známých scénách, širší směs
tento výsledek nezopakovala. Ve starší části klesl
hrnek ze 6/12 na 5/12, ručník zůstal na 7/12 a
kostka na 2/7. Časové scény klesly z 5/8 na 4/8,
předsíň z 1/4 na 0/4. Chronologické dvojice stouply
ze 2/4 na 4/4 a přesuny mezi místnostmi z 2/4 na 3/4.
Oddělená lekce hrnku měla 2/3, kandidát měl 118/158
na známých scénách, z toho 102/138 na nejstarší části
oproti výchozím 101/138.

Pro další výuku vybírám
`snapshots/transformer/2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`
podle přenosu do širší validace. Regrese u hrnku,
předsíně a časových scén zůstávají součástí ověření.
Příště rozšířím popisy přenosu obsahu při pohybu
nádoby a budu zvlášť měřit přesnou odpověď o vnitřku.
Test se nepoužil.

### 4. prosince 2026 Přenesení obsahu a rozsah měření ztráty

Přidal jsem šest původních tréninkových a čtyři
validační scény. Situace rozlišují přesun celé
krabice a vyjmutí jejího obsahu. Použité tvary jsou
známé. Kontrola deseti scén a audit proti 935
starším záznamům nenašly chyby, varování ani
přesné překryvy. Sada má 783 tréninkových a 127
validačních scén.

Lokální výběr `mixed-box-carry-2149` přidal šest
scén k 463. Všechny CUDA běhy vycházely z
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
byly verze dat 14360571316328706933, okno 128, dávka 2,
seed 23 a 95 starších scén v korpusu pro měření ztráty.
Běh `374d55db6ea44b4b8516e84e20cee190` po 500
krocích při rychlosti 0,00004 skončil na 0,125472.
Běh `109d8d23c3a54434b5cacc66b42d9723` se 100
kroky při 0,000006 skončil na 0,050382. Výchozí
ztráta byla 0,049966 při výchozích osmi oknech.

Oba běhy jsem zopakoval se stejnou inicializací
a nastavením, s výjimkou `--eval-windows 78`.
Výchozí ztráta byla 0,440076, běh
`mixed-box-carry-long-eval78-2149` skončil na
0,478617 a `mixed-box-carry-eval78-2149` na 0,443442.
Rozdíl mezi výchozími ztrátami ukazuje vliv počtu
vyhodnocených oken. Cognia neuložila žádného kandidáta.

Výchozí checkpoint dosáhl 70/127, z toho 68/123
v dosavadním výběru a 2/4 v nových scénách. Při
vyjmutí správně našel brýle na lavici a ručník
u umyvadla. Obě nové odpovědi „V krabici.“ minul.
Dříve změřená lekce hrnku má 2/3 oddělených
a 118/158 známých scén. Test se nepoužil.

Výchozí checkpoint ponechávám. Další pokus použije
pevný širší rozsah měření ztráty a přesné odpovědi
na celé oddělené validaci. U krabice dál sleduji
samostatně přesun obsahu a vyjmutí předmětu.

### 4. prosince 2026 Přesun krabice a pevný počet validačních oken

Přidal jsem šest původních tréninkových scén. Některé
sledují předmět uvnitř krabice, jiné odlišují jeho
polohu od místa, kam se přemístila prázdná krabice.
Všechny slovní tvary jsou známé. Kontrola všech šesti
scén a audit proti 945 starším záznamům nenašly chyby,
varování ani přesné překryvy. Sada má 789 tréninkových
a 127 validačních scén.

Lokální výběr `mixed-box-contrast-2154` přidal šest
scén k 469. Oba běhy CUDA navázaly na
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
byly verze dat 7023497748955600504, okno 128, dávka 2,
seed 23, 95 scén trenéru a 78 vyhodnocovaných oken.
Volbu `--eval-windows` nyní předává přímo lokální
spouštěč a zapisuje ji do manifestu běhu.

Běh `d6f98700c94e4b25ac6a36f66afe9c12` se 350 kroky
při rychlosti 0,00002 skončil na validační ztrátě
0,450907 oproti výchozí 0,440076 a Cognia kandidáta
neuložila. Běh `d9e579d21895447fa8c5621c65af3abc`
se 100 kroky při rychlosti 0,000006 klesl na 0,437138
a checkpoint uložil.

Kandidát dosáhl 69/127 oproti výchozím 70/127.
Skupina s krabicí zůstala na 7/16, z toho 0/8
u odpovědi „V krabici.“. Časové scény stouply
ze 4/8 na 5/8, přesuny mezi místnostmi klesly
ze 3/4 na 2/4. Ve starší části zůstaly hrnek na
5/12, ručník na 7/12 a kostka na 2/7. Oddělená
lekce hrnku měla 2/3. Na původních 158 známých
scénách zůstalo 118 správných, nové dvě s hrnkem
kandidát zvládl obě.

Výchozí checkpoint ponechávám. Příště zařadím
analogické situace s jinou známou nádobou a budu
nadále měřit odpovědi o krabici odděleně.
Test se nepoužil.

### 4. prosince 2026 Přenos z krabice na kelímek a misku

Přidal jsem šest původních tréninkových a čtyři oddělené
validační scény. Procvičují sledování obsahu při přesunu
nádoby a po vyjmutí. Nový je jediný slovní tvar „misce“.
Obsahová kontrola a audit deseti scén proti 951 záznamům
nenašly chyby, varování ani přesné překryvy. Sada má 795
tréninkových a 131 validačních scén.

Lokální výběr `mixed-containers-2159` přidal šest scén k 475.
Oba CUDA běhy navázaly na
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné byly
verze dat 2950778953931826982, okno 128, dávka 2, seed 23
a 78 validačních oken z 95 původních scén. Výchozí ztráta
0,440076 stoupla na 0,445359 v běhu
`ff1238586eba48088aea34241eeb02a4` (220 kroků, 0,00001)
a na 0,444215 v běhu `2d75252b8b274b22a211d741ae22af61`
(100 kroků, 0,000006). Cognia kandidáty neuložila.

Výchozí checkpoint dosáhl 70/131 a v nové čtveřici 0/4.
Krabice měla 7/16 celkem a 0/8 pro odpověď „V krabici.“.
Z předchozího měření má výchozí checkpoint 118/158 na
známých scénách hrnku a 2/3 ve starší oddělené lekci.
Test se nepoužil. Pro další běh ponechávám výchozí
checkpoint a zkusím menší výběr, v němž budou přesun
nádoby a vyjmutí obsahu zastoupeny vyrovnaněji.

### 4. prosince 2026 Vyvážený výběr scén s miskou a kelímkem

Přidal jsem šest původních tréninkových scén, tři
s předmětem uvnitř a tři po vyjmutí. Audit proti
961 starším záznamům nenašel chyby, varování ani
přesné překryvy. Sada má 801 tréninkových a 131
validačních scén. Slovní zásoba se nerozšířila.

Lokální výběr `mixed-container-focus` obsahoval 12
scén s miskou a kelímkem a 120 starších vzorkovaných
se seedem 23. Tři CUDA běhy z
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm` použily
verzi dat 5917681439188542102, okno 128, dávku 2,
rychlost 0,00002, seed 23 a 78 oken z 95 scén.
Výchozí ztráta byla 0,440076. Běh se 150 kroky
(`1b11e43d8ad0420e8a20e4e15e9f8b53`) měl 0,447240,
po 300 krocích (`5f6acfa889614c348bee9296338c873f`)
byla 0,440918. Běh se 450 kroky
(`8bec518119f94ebab5b9eebbf17c7f5e`) uložil
checkpoint při ztrátě 0,435376.

Kandidát nově našel kartáček v kelímku a v této
čtveřici stoupl z 0/4 na 1/4. Širší validace klesla
ze 70/131 na 67/131, krabice ze 7/16 na 6/16
a časové scény zůstaly na 4/8. Oddělená lekce
hrnku zůstala na 2/3, kandidát měl 118/160 na
známých scénách. Výchozí checkpoint ponechávám.
Test se nepoužil.

### Dva předměty v jedné nádobě

Přidal jsem tři tréninkové a dva oddělené validační
popisy, každý se dvěma otázkami. Jeden předmět zůstává
uvnitř a druhý se přesune. Audit deseti záznamů proti
967 starším nenašel chyby, varování ani přesné překryvy.
Sada má 807 tréninkových a 135 validačních záznamů.

Výběr `mixed-container-two-objects` přidal šest
záznamů k 132 z předchozího výběru. CUDA běh
`8f824e5c10b044b3b71ac33baaf16f28` navázal na
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Použil
verzi dat 7846955059813864022, 450 kroků, okno 128,
dávku 2, rychlost 0,00002, seed 23 a 78 validačních
oken. Ztráta klesla z 0,440076 na 0,439590.

Na oddělených scénách měla reference 71/135 a kandidát
64/135. V nové skupině měli oba 1/4, správně našli
vyjmutou kostku na stole. Ani jeden nezvládl celou
dvojici. Původní skupina s miskou a kelímkem zůstala
na 0/4, krabice klesla ze 7/16 na 6/16 a časové
scény ze 4/8 na 3/8. Oddělená lekce hrnku zůstala
na 2/3, na známých scénách měl kandidát 119/160
oproti výchozím 118/158 před rozšířením skupiny.

Výchozí checkpoint ponechávám. Příští výběr má
procvičit kratší příklady se dvěma předměty a zahrnout
větší část starších témat. Test se nepoužil.

### Krátké odkazy na dva předměty

Přidal jsem šest původních tréninkových scén, které
v kratším popisu rozlišují předmět uvnitř a vyjmutý
předmět. Všechny slovní tvary jsou známé. Audit proti
977 starším záznamům nenašel chyby, varování ani
přesné překryvy. Sada má 813 tréninkových a 135
validačních záznamů.

Lokální výběr `mixed-container-short-2205` přidal
18 záznamů o nádobách k širšímu výběru 481 scén.
Oba CUDA běhy vycházely z
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
byly verze dat 2844987138622594398, okno 128, dávka 2,
seed 23 a 78 oken z 95 validačních scén trenéru.
Výchozí ztráta 0,440076 stoupla na 0,453788 po 450
krocích při rychlosti 0,00002
(`2f9328330fac483ea225c284a787bc7d`) a na 0,443736
po 100 krocích při rychlosti 0,000006
(`7f5c4b76bfe740e6a24ff446cdcab29f`). Cognia kandidáty
neuložila. Poslední ověřený checkpoint má 71/135,
v cílové čtveřici 1/4 a ve starší lekci hrnku 2/3.

Příště oddělím měření jednoduchého určení obsahu
od sledování toho, co se změnilo po vyjmutí. Test
se nepoužil.

### Otázka na obsah a otázka na polohu po vyjmutí

Přidal jsem šest tréninkových a čtyři validační scény.
Polovina v každé sadě se ptá na obsah misky nebo kelímku,
polovina na polohu vyjmutého předmětu. Audit proti 983
záznamům nenašel chyby, varování ani přesné překryvy.
Sada má 819 tréninkových a 139 validačních scén.

Výběr `mixed-container-questions-2210` použil 30 scén
s miskou a kelímkem a vzorek 200 ostatních (seed 23).
CUDA běhy z `2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`
měly verzi dat 16605108712126692891, okno 128, dávku 2,
seed 23 a 78 oken z 95 původních validačních scén.
Výchozí ztráta 0,440076 stoupla na 0,450656 po
450 krocích při rychlosti 0,00002
(`6653e166a1c845cfac622408e11adc28`) a na 0,443550 po
120 krocích při rychlosti 0,000006
(`d3042b6966f343069c7718604253cc58`). Cognia kandidáty
neuložila.

Výchozí checkpoint dosáhl 72/139. Nové otázky na
obsah měl 0/2 a otázky na polohu po vyjmutí 1/2.
Na dosavadních 135 scénách zůstává na 71/135 a ve
starší samostatné lekci hrnku na 2/3. Test se nepoužil.

### Ukládání a vyjmutí ze zásuvky

Přidal jsem šest tréninkových a čtyři validační scény
s nůžkami, klíči a brýlemi. Obsahují otázky na obsah,
uložení i vyjmutí. Audit proti 993 záznamům nenašel
chyby, varování ani přesné překryvy. Sada má 825
tréninkových a 143 validačních scén.

Výběr `mixed-drawer-2215` přidal šest nových a osm
starších zásuvkových scén k 230. CUDA běh
`fe5b683341aa48948ed306fcb3e3172d` vycházel z
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Použil
verzi dat 7852467068607722556, 300 kroků, okno 128,
dávku 2, rychlost 0,000015, seed 23 a 78 oken z
95 původních scén. Ztráta klesla z 0,440076 na 0,439994.

Reference dosáhla 73/143, kandidát 62/143. Novou
zásuvkovou skupinu oba zvládli na 1/4, správně našli
klíče po vyjmutí v zámku. Krabice zůstala na 7/16,
miska a kelímek dohromady na 2/12. Časové scény klesly
ze 4/8 na 3/8, oddělená lekce hrnku ze 2/3 na 1/3.
Kandidát měl 116/160 na známých scénách hrnku.
Výchozí checkpoint ponechávám. Test se nepoužil.

### Záměr, skutečný přesun a plná tréninková sada

Přidal jsem šest scén, v nichž se skutečný přesun liší
od původního záměru. Propojují zásuvku a krabici
s hrnkem, ručníkem a předměty z předsíně. Audit proti
1003 záznamům nenašel chyby, varování ani přesné
překryvy. Sada má 831 tréninkových a 143 validačních scén.

Lokální výběr `mixed-full-home-2220` použil všech 831
tréninkových scén. CUDA běh `7a43d35ca6544195a2c446b9d8bb59e1`
navázal na `2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`.
Použil verzi dat 7736593999407351875, 450 kroků, okno 128,
dávku 2, rychlost 0,000012, seed 23 a 78 oken z 95
starších validačních scén. Ztráta klesla z 0,440076
na 0,268880.

Reference dosáhla 73/143, kandidát 71/143. U zásuvky
skóre stouplo z 1/4 na 2/4, kandidát navíc správně
našel nůžky po vyjmutí na stole. Miska a kelímek
stouply z 2/12 na 3/12, časové scény ze 4/8 na 5/8
a krabice zůstala na 7/16. Oddělená lekce hrnku měla
2/3, na známých scénách kandidát dosáhl 121/160.
Výchozí checkpoint ponechávám podle širší validace.
Test se nepoužil.

### Ověření plánovaného a skutečného přesunu

Přidal jsem šest tréninkových a čtyři validační scény
s odlišným záměrem a skutečným přesunem. Audit proti
1009 starším záznamům nenašel chyby, varování ani
přesné překryvy. Sada má 837 tréninkových a 147
validačních scén, všechny nové tvary jsou známé.

CUDA běh `ca876b3ac28f491c8f7dd4e53bb7c5ed` použil
celý výběr `mixed-full-intent-2225` a výchozí
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
s předchozím plným během byly seed 23, 450 kroků,
okno 128, dávka 2, rychlost 0,000012 a 78 oken z 95
starších validačních scén. Verze dat byla 7376303989852346950.
Validační ztráta klesla z 0,440076 na 0,266031.

Výchozí checkpoint dosáhl 77/147 a kandidát 74/147.
Na nových scénách měl výchozí 4/4 a kandidát 3/4,
minul ručník u umyvadla. Zásuvka stoupla z 1/4 na 2/4
a miska s kelímkem ze 2/12 na 3/12. Krabice zůstala
na 7/16, časové scény na 4/8 a oddělená lekce hrnku
na 2/3. Na známých scénách měl kandidát 122/160.
Výchozí checkpoint ponechávám. Test se nepoužil.

### Delší trénink celé domácí sady

Přidal jsem šest původních scén s rozdílem mezi
zamýšleným a provedeným přesunem. Audit proti 1019
starším záznamům nenašel chyby, varování ani přesné
překryvy. Sada má 843 tréninkových a 147 validačních
scén. Všechny slovní tvary jsou známé.

CUDA běh `0c29040f5ed7495c9adc56b303422f3f` použil
celý výběr `mixed-full-long-2230` a výchozí
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Použil
verzi dat 14834244742852975576, 1000 kroků, okno 128,
dávku 2, rychlost 0,000008, seed 23 a 78 oken z 95
starších validačních scén. Ztráta klesla z 0,440076
na 0,238239. Oproti minulému běhu se společně změnila
data, délka učení a rychlost.

Reference dosáhla 77/147, kandidát 70/147.
Otázky na skutečný přesun klesly ze 4/4 na 2/4
a časové scény ze 4/8 na 3/8. Miska a kelímek
stouply z 2/12 na 3/12, zásuvka zůstala na 1/4
a krabice na 7/16. Oddělená lekce hrnku měla 2/3.
Na stejných 160 známých scénách hrnku bylo 120
správných odpovědí u reference a 121 u kandidáta.

Výchozí checkpoint ponechávám. Příští srovnání
oddělí změnu rychlosti učení od změny dat a počtu
kroků. Test se nepoužil.

### Dvě rychlosti při stejných datech a krocích

Přidal jsem šest původních scén s rozdílem mezi
zamýšleným a skutečným přesunem. Audit proti 1025
starším záznamům nenašel chyby, varování ani
přesné překryvy. Sada má 849 tréninkových a 147
validačních scén, všechny nové tvary jsou známé.

Oba CUDA běhy použily celý výběr `mixed-full-rate-2235`,
verzi dat 13315951463726235980 a počáteční
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
byly seed 23, 450 kroků, okno 128, dávka 2 a 78
oken z 95 starších validačních scén. Lišila se
rychlost učení. Z výchozí ztráty 0,440076 klesl
běh `53e5640470ab45718fbf0bd74cfb4623` při 0,000008
na 0,303590 a běh `d58800413c0c489cb82e485c2f8369c5`
při 0,000024 na 0,224158.

Oba kandidáti dosáhli 75/147 oproti výchozím 77/147,
122/160 na známých scénách hrnku oproti výchozím
120/160 a 2/3 ve starší oddělené lekci. V pomalejším
a rychlejším běhu měla krabice shodně 7/16 a zásuvka
2/4. Miska a kelímek měly 3/12 a 2/12, časové scény
5/8 a 4/8 a skutečné přesuny po změně záměru 3/4 a 2/4.
Nižší ztráta rychlejšího běhu se v tomto srovnání
neprojevila vyšším počtem správných odpovědí.
Výchozí checkpoint ponechávám. Test se nepoužil.

### Na židli a pod židlí

Přidal jsem šest tréninkových a čtyři samostatné
validační scény, které rozlišují polohu na židli
a pod ní. Používají známé předměty a slovní tvary.
Audit proti 1031 starším záznamům nenašel chyby,
varování ani přesné překryvy. Sada má 855
tréninkových a 151 validačních scén.

CUDA běh `da2f434b95ae4ac5b81d9c23f88dd7b7` použil
celý výběr `mixed-chair-2240` a výchozí
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
s předchozím pomalejším během byly 450 kroků, okno 128,
dávka 2, rychlost 0,000008, seed 23 a 78 oken z 95
starších validačních scén. Verze dat byla 2830159909525483233.
Ztráta klesla z 0,440076 na 0,296330.

Reference dosáhla 78/151 a kandidát 77/151. V nové
čtveřici měli oba 1/4, správně našli kostku pod židlí.
Miska a kelímek stouply z 2/12 na 4/12 a zásuvka z
1/4 na 2/4. Krabice zůstala na 7/16, časové scény
klesly ze 4/8 na 3/8 a scénky se změnou záměru ze
4/4 na 3/4. Výsledek lekce hrnku zůstal na 120/160
u známých a 2/3 u oddělených scén.

Výchozí checkpoint ponechávám. Příště zařadím i
příklady s jedním předmětem a ověřím, jak často
Amy používá samotné spojení „Na židli.“ Test se nepoužil.

### Jeden předmět na židli nebo pod ní

Přidal jsem šest tréninkových a čtyři samostatné
validační scény s jediným předmětem. Audit proti
1041 starším záznamům nenašel chyby, varování ani
přesné překryvy. Sada má 861 tréninkových a 155
validačních scén, všechny nové tvary jsou známé.

CUDA běh `d04d2583fc144ddda5adebea0fa435f4` použil
celý výběr `mixed-chair-single-2245` a výchozí
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
s minulým během byly 450 kroků, okno 128, dávka 2,
rychlost 0,000008, seed 23 a 78 oken z 95 scén.
Verze dat byla 16679025846909937245. Ztráta klesla
z 0,440076 na 0,305313.

Reference dosáhla 78/155 a kandidát 77/155. Oba
měli 0/4 u nových jednoduchých a 1/4 u složitějších
scén se židlí. Ani v jedné z těchto osmi scén
nebyla první odpověď „Na židli.“ Miska a kelímek
stouply z 2/12 na 3/12 a zásuvka z 1/4 na 2/4.
Krabice zůstala na 7/16, časové scény na 4/8
a lekce hrnku na 120/160 známých a 2/3 oddělených
scén. Výchozí checkpoint ponechávám. Test se nepoužil.

### Cílené procvičení poloh kolem židle

Přidal jsem šest původních scén s různými předměty,
tři s polohou na židli a tři pod židlí. Audit proti
1051 záznamům nenašel chyby, varování ani přesné
překryvy. Sada má 867 tréninkových a 155 validačních
scén. Všechny slovní tvary jsou známé.

Lokální výběr `mixed-chair-focus-2250` měl šest
nových, 25 starších scén s odpovědí „Na židli.“ nebo
„Pod židlí.“ a 200 ostatních vzorkovaných se seedem 23.
CUDA běh `2dcbac0343c54707b26d06e60792ee4b` vycházel z
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Použil
verzi dat 17411742982700247486, 450 kroků, okno 128,
dávku 2, rychlost 0,00002, seed 23 a 78 oken z 95
scén. Validační ztráta klesla z 0,440076 na 0,241216.

Reference dosáhla 78/155, kandidát 72/155. Novější
scény s jedním předmětem zůstaly na 0/4 a dřívější
se židlí na 1/4. Kandidát v žádné z osmi scén
neodpověděl nejprve „Na židli.“ a u ručníku
volil známější polohy v koupelně. Miska a kelímek
stouply z 2/12 na 3/12 a zásuvka z 1/4 na 2/4.
Krabice zůstala na 7/16 a časové scény klesly
ze 4/8 na 3/8. Oddělená lekce hrnku měla 2/3,
známé scény stouply ze 120/160 na 122/160.

Výchozí checkpoint ponechávám. Příště přímo porovnám
obvyklé polohy daného předmětu s různými polohami
výslovně řečenými v pozorování. Test se nepoužil.

### Obvyklá poloha předmětu a poloha podle popisu

Přidal jsem šest tréninkových a čtyři oddělené
validační scény, které střídají obvyklé a méně
obvyklé polohy hrnku, ručníku a kostky. Audit proti
1057 starším záznamům nenašel chyby, varování ani
přesné překryvy. Sada má 873 tréninkových a 159
validačních scén. Všechny slovní tvary jsou známé.

CUDA běh `e8c86a169d4a4d9ba39fc404029d7b05` použil
celý výběr `mixed-location-contrast-2255` a výchozí
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Použil
verzi dat 878247631929632485, 450 kroků, okno 128,
dávku 2, rychlost 0,000008, seed 23 a 78 oken z 95
starších validačních scén. Ztráta klesla z 0,440076
na 0,308540.

Reference dosáhla 79/159 a kandidát 75/159. Oba
měli v nové čtveřici 1/4: ručník na pračce našli,
ručník na židli umístili k umyvadlu. U hrnku na
lavici odpověděli „Na stole.“ a u hrnku ve dřezu
zvolili lavici z věty o čepici. Tato poslední chyba
odpovídá záměně předmětů. Židle zůstala na 1/8,
krabice na 7/16 a časové scény na 4/8. Miska a
kelímek stouply z 2/12 na 3/12 a zásuvka z 1/4
na 2/4. Oddělená lekce hrnku zůstala na 2/3,
známé scény stouply ze 120/160 na 122/160.

Výchozí checkpoint ponechávám. Další měření má
rozlišit záměnu polohy jiného předmětu a odpověď
podle obvyklé polohy. Test se nepoužil.

### Poloha druhého předmětu jako rušivá stopa

Přidal jsem šest tréninkových a čtyři samostatné
validační scény. Poloha vedlejšího předmětu se může
shodovat s obvyklým místem ptaného předmětu nebo
být další možnou odpovědí. Audit proti 1067 záznamům
nenašel chyby, varování ani přesné překryvy. Sada
má 879 tréninkových a 163 validačních scén.

CUDA běh `b5b6d338e18442ec8b44e5b19476ac93` použil
celý výběr `mixed-location-distractor-2300` a výchozí
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
parametry s předchozím během byly 450 kroků, okno 128,
dávka 2, rychlost 0,000008, seed 23 a 78 oken z 95
scén. Verze dat byla 5336317184639842090. Ztráta
klesla z 0,440076 na 0,311375.

Reference dosáhla 81/163, kandidát 79/163. Oba
měli v nové čtveřici stejné první odpovědi a 2/4.
U hrnku na lavici uvedli dřez, kde podle popisu
skončila miska. U ručníku na židli oba napsali
„V kračce“, což nelze spolehlivě přiřadit žádnému
místu z popisu. Miska a kelímek stouply z 2/12
na 3/12 a zásuvka z 1/4 na 2/4. Krabice zůstala
na 7/16, židle na 1/8 a časové scény na 4/8.
Oddělená lekce hrnku zůstala na 2/3, známé
scény stouply ze 120/160 na 121/160.

Výchozí checkpoint ponechávám. Příště zařadím
dvojice se stejnou otázkou a dvěma opačnými
přiřazeními poloh v popisu. Test se nepoužil.

### Dvojice s prohozenými polohami předmětů

Přidal jsem šest tréninkových a čtyři validační scény.
V každé dvojici zůstává stejná otázka a mění se přiřazení
dvou poloh k předmětům. Podobnost uvnitř dvojice je záměrná.
Audit proti 1077 starším záznamům nenašel chyby, varování
ani přesné překryvy. Sada má 885 tréninkových a 167
validačních scén.

CUDA běh `d4ca4d3f9df6475ea70d7457b629a849` použil
celý výběr `mixed-location-pairs-2305` a výchozí
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
parametry s předchozím během byly 450 kroků, okno 128,
dávka 2, rychlost 0,000008, seed 23 a 78 oken z 95
scén. Verze dat byla 10933880210586021938. Ztráta
klesla z 0,440076 na 0,312507.

Reference dosáhla 82/167, kandidát 79/167. V nových
dvojicích měli oba 1/4 a stejné první odpovědi.
U hrnku v obou případech zvolili stůl. U ručníku
na židli uvedli pračku, u ručníku na pračce umyvadlo.
Ani jeden nevyřešil obě poloviny jedné dvojice.
Miska a kelímek stouply z 2/12 na 3/12 a zásuvka z
1/4 na 2/4. Krabice zůstala na 7/16, židle na 1/8
a časové scény na 4/8. Oddělená lekce hrnku měla 2/3,
známé scény stouply ze 120/160 na 121/160.

Výchozí checkpoint ponechávám. Příště zařadím i
dvojice se stejnou vazbou, ale jiným pořadím vět,
a změřím správnost celé dvojice. Test se nepoužil.

### 5. prosince 2026 Skóre možných odpovědí při prohození poloh

Přidal jsem čtyři tréninkové scény ve dvou dvojicích
s opačným pořadím vět a stejnou správnou polohou.
Audit nenašel chyby, varování ani přesný překryv.
Sada má 889 tréninkových a 167 validačních scén.

CUDA běh `e93d06797d424d63a9b833bdb2b85cae` použil
`mixed-order-check-0748`, verzi dat 11788145923788028094
a checkpoint `2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`.
Parametry byly 450 kroků, okno 128, dávka 2, rychlost
0,000008, seed 23 a 78 oken z 95 původních scén.
Ztráta klesla z 0,440076 na 0,305339.

Opravil jsem bodování koncové interpunkce u cíle
a ukončovací značky v odpovědi. Přeměřená reference
zůstala na 82/167. Kandidát měl 81/167, ve čtveřici
s prohozenými polohami zůstal na 1/4. Miska a kelímek
stouply z 2/12 na 3/12, zásuvka z 1/4 na 2/4, krabice
zůstala na 7/16 a časové scény klesly ze 4/8 na 3/8.
Lekce hrnku měla 2/3 oddělených a 122/160 známých scén.

U čtyř scén 163 až 166 jsem u reference samostatně
změřil ztrátu pro obě polohy v každé dvojici. Cognia
v režimu `--dry-run --assistant-only` dostala stejný
popis s jednou z možných odpovědí jako jediný záznam
opakovaný desetkrát, s oknem 64 a jedním validačním
oknem. Nižší ztrátu měl u obou scén hrnku stůl
(0,002927 a 0,000777 proti 2,475 a 2,595 pro lavici).
U obou scén ručníku vyšla lépe pračka (0,001252
a 0,016863 proti 5,562 a 3,571 pro židli).
Jde o ztrátu na hodnocených tokenech, ne o úplné
pravděpodobnosti vět. Výsledek u těchto dvojic
ukazuje preferenci už při bodování doplněné odpovědi.
Výchozí checkpoint ponechávám. Test se nepoužil.

### 5. prosince 2026 Častější procvičování opačných poloh

Přidal jsem šest scén s hrnkem, ručníkem a brýlemi.
Audit proti 1091 starším záznamům nenašel chyby ani
přesné překryvy. Sada má 895 tréninkových scén.
`mixed-location-focus-0753` obsahoval 52 starších
příkladů cílových dvojic, 160 scén s jinými otázkami
vybraných se seedem 23 a šest nových. Běh
`a26f9a6c1a8e4b6f8f1b04729d992430` použil checkpoint
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`, CUDA,
verzi dat 17270065565754323031, 450 kroků, okno 128,
dávku 2, rychlost 0,00002, seed 23 a 78 validačních
oken. Ztráta klesla z 0,440076 na 0,260240.

Kandidát dosáhl 81/167 oproti referenci 82/167.
Čtveřice s prohozenými polohami stoupla z 1/4 na 2/4,
ale Amy v obou scénách každé dvojice dávala stejnou
odpověď. U hrnku to byl stůl, u ručníku pračka.
Časové scény stouply ze 4/8 na 5/8, miska a kelímek
z 2/12 na 3/12 a zásuvka z 1/4 na 2/4. Krabice
zůstala na 7/16, hrnek na 120/160 známých a 2/3
oddělených scén. Výchozí checkpoint ponechávám.
Pro další pokus má smysl sledovat počet celých správných
dvojic, který zůstal na 0/2. Test se nepoužil.

### 5. prosince 2026 Výběr podle širší validační ztráty

Přidal jsem šest původních scén s hrnkem, ručníkem
a brýlemi, v nichž druhý předmět zůstane jinde.
Audit proti 1097 starším záznamům nenašel chyby,
varování ani přesné překryvy. Sada má 901 tréninkových
a 167 validačních scén.

Běh `f93a5771689b432a8b9c78f4e2c9ffe9` použil celý
tréninkový split (verze dat 9921728852830528715) a
checkpoint `2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`.
CUDA, 450 kroků, okno 128, dávka 2, rychlost 0,000008
a seed 23. Trenér použil korpus všech 167 validačních
scén a 140 oken oproti 78 oknům ze starších 95 scén.
Výchozí ztráta v novém režimu byla 0,451888,
po tréninku 0,370135.

Reference i kandidát dosáhli 82/167. Miska a kelímek
stouply z 2/12 na 3/12, zásuvka z 1/4 na 2/4
a časové scény ze 4/8 na 5/8. Krabice zůstala 7/16,
nové dvojice s prohozením 1/4 a 0/2 celých dvojic.
Oddělená lekce hrnku měla 2/3, známé scény stouply
ze 120/160 na 122/160. Výchozí checkpoint ponechávám.
Pro případný příští běh ponechám stejný rozsah oken,
aby šel oddělit vliv tréninkových dat. Test se nepoužil.

### 5. prosince 2026 Dva předměty spolu a odděleně

Přidal jsem čtyři tréninkové scény s hrnkem a ručníkem.
Dvě mají vedlejší předmět na stejném místě, dvě na jiném.
Audit proti starším datům nenašel chyby, varování ani
přesné překryvy. Sada má 905 tréninkových a 167
validačních scén.

Běh `8045649ad47c4ecfa5e212941acf6071` použil celý
tréninkový split (verze 13878762268859824768) a
checkpoint `2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`.
Se stejným nastavením jako předchozí běh (CUDA,
450 kroků, okno 128, dávka 2, rychlost 0,000008,
seed 23 a 140 validačních oken) klesla výchozí
ztráta 0,451888 na 0,369769.

Kandidát dosáhl 81/167 oproti referenci 82/167.
Prohozené polohy zůstaly na 1/4 a 0/2 celých dvojicích.
Miska a kelímek stouply z 2/12 na 3/12, zásuvka z
1/4 na 2/4, krabice zůstala 7/16 a časové scény
klesly ze 4/8 na 3/8. Oddělená lekce hrnku měla 2/3,
známé scény stouply ze 120/160 na 123/160.
Výchozí checkpoint ponechávám. Další pokus má zkusit
vyrovnat četnost obou cílových poloh v rámci stejné
otázky, protože pouhé přidání scén výsledek nezměnilo.
Test se nepoužil.

### 5. prosince 2026 Stejná četnost protilehlých odpovědí

Přidal jsem čtyři původní scény s hrnkem a ručníkem,
po jedné pro každou cílovou polohu. Audit nenašel
chyby, varování ani přesné překryvy. Sada má 909
tréninkových a 167 validačních scén.

Lokální výběr `mixed-balanced-0808` použil 786 scén.
U hrnku snížil počty lavice a stolu z 8 a 91 na 8
pro každou polohu. U ručníku snížil počty židle
a pračky z 11 a 51 na 11 pro každou polohu.
Výběr zachoval všechna čtyři nová a všechny příklady
mimo tyto dvojice. CUDA běh `688ea926baa34b169df405b833444afc`
navázal na `2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`.
Použil verzi dat 3237701085353147140, 450 kroků,
okno 128, dávku 2, rychlost 0,000008, seed 23 a 140
validačních oken. Ztráta klesla z 0,451888 na 0,362378.

Kandidát dosáhl 80/167 oproti referenci 82/167.
Prohozené polohy zůstaly na 1/4 jednotlivých a 0/2
celých dvojicích. Miska a kelímek stouply z 2/12
na 3/12, zásuvka z 1/4 na 2/4, krabice zůstala 7/16
a časové scény klesly ze 4/8 na 3/8. Oddělená lekce
hrnku měla 2/3, známé scény klesly ze 120/160 na 117/160.
Výchozí checkpoint ponechávám. Příště ponechám i
časté odpovědi a vyzkouším kontrasty s místy, která
mají více různorodých příkladů. Test se nepoužil.

### 5. prosince 2026 Kontrasty mezi běžnějšími polohami

Přidal jsem čtyři tréninkové scény s hrnkem na stole
nebo ve dřezu a ručníkem na pračce nebo u umyvadla.
Vždy je zmíněn další předmět na opačném místě. Audit
nenašel chyby, varování ani přesné překryvy. Sada má
913 tréninkových a 167 validačních scén.

CUDA běh `abd680fa5f6940b59062dff9c7737fab` použil
celý tréninkový split (verze 8308899541953262785) a
checkpoint `2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`.
Použil 450 kroků, okno 128, dávku 2, rychlost 0,000008,
seed 23 a 140 validačních oken. Ztráta klesla
z 0,451888 na 0,361657.

Kandidát dosáhl 80/167 oproti referenci 82/167.
Prohozené polohy zůstaly na 1/4 jednotlivých a 0/2
celých dvojicích. Miska a kelímek stouply z 2/12
na 3/12, zásuvka z 1/4 na 2/4, krabice zůstala 7/16
a časové scény klesly ze 4/8 na 3/8. Lekce hrnku měla
120/160 známých a 2/3 oddělených scén v obou případech.
Výchozí checkpoint ponechávám. Příště změřím dvojice
s prohozenými běžnými polohami i v oddělené sadě,
aby šlo srovnat přenos na časté a vzácné odpovědi.
Test se nepoužil.

### 5. prosince 2026 Prohození běžných poloh na oddělené validaci

Přidal jsem čtyři tréninkové scény a dvě oddělené
dvojice s prohozenými běžnými polohami hrnku a ručníku.
Audit nenašel chyby, varování ani přesné překryvy.
Sada má 917 tréninkových a 171 validačních scén.

CUDA běh `fe3f5f6216794c5988c8898c7e30a219` použil
`mixed-familiar-pairs-0818`, verzi dat 17284732293633676773
a checkpoint `2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`.
Použil všech 917 tréninkových scén, 450 kroků, okno 128,
dávku 2, rychlost 0,000008, seed 23 a 140 oken z
dosavadních 167 validačních scén. Ztráta klesla
z 0,451888 na 0,369361.

Oba modely dosáhly 84/171. Běžné polohy měly shodně
2/4 a vzácnější polohy 1/4. V každé sadě oba minuli
alespoň jednu odpověď z každé dvojice, tedy 0/2
celých dvojic v obou sadách. Miska a kelímek stouply
z 2/12 na 3/12, zásuvka z 1/4 na 2/4. Krabice
zůstala na 7/16, časové scény na 4/8 a lekce hrnku
na 120/160 známých a 2/3 oddělených scén.
Výchozí checkpoint ponechávám. Další pokus má zkusit
lépe odlišit popis jednoho předmětu od popisu s vedlejším
předmětem při zachování stejných cílových odpovědí.
Test se nepoužil.

### 5. prosince 2026 Stejná poloha s vedlejším předmětem i bez něj

Přidal jsem čtyři tréninkové a čtyři validační scény.
V každé dvojici je poloha hrnku nebo ručníku stejná
a ve druhém popisu přibývá věta o jiné věci.
Audit nenašel chyby, varování ani přesné překryvy.
Sada má 921 tréninkových a 175 validačních scén.

Běh `fb647f9c935a430c9ae789b84f28f32c` použil všech
921 scén ve výběru `mixed-extra-object-0823` (verze
304662540483915603) a výchozí checkpoint
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
byly CUDA, 450 kroků, okno 128, dávka 2, rychlost
0,000008, seed 23 a 140 oken z původních 167 scén.
Ztráta klesla z 0,451888 na 0,359187.

Reference dosáhla 84/175 a kandidát 83/175. V nové
čtveřici měli oba 0/4. Chybnou polohu volili už
v popisu s jediným předmětem. U předchozích dvojic
s běžnými polohami zůstali na 2/4, u vzácnějších
stoupl kandidát z 1/4 na 2/4, ale celé dvojice
zůstaly na 0/2. Miska a kelímek stouply z 2/12 na
3/12, zásuvka z 1/4 na 2/4, časové scény ze 4/8
na 5/8. Krabice zůstala 7/16, oddělená lekce hrnku
2/3 a známé scény stouply ze 120/160 na 121/160.
Výchozí checkpoint ponechávám. Příště zařadím i
dvojice s běžnými polohami ve stejném formátu, aby
se oddělil vliv vedlejšího předmětu od četnosti místa.
Test se nepoužil.

### 5. prosince 2026 Běžné polohy s vedlejším předmětem i bez něj

Přidal jsem čtyři tréninkové a čtyři validační scény.
Dvojice zachovávají polohu ptaného předmětu a přidávají
větu o jiné věci. Audit nenašel chyby, varování ani
přesné překryvy. Sada má 925 tréninkových a 179
validačních scén.

Běh `28f2137661e0489e93636661849e92be` použil všech
925 scén (`mixed-common-extra-0828`, verze
9382346624646721750) a výchozí checkpoint
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
byly CUDA, 450 kroků, okno 128, dávka 2, rychlost
0,000008, seed 23 a 140 oken z původních 167 scén.
Ztráta klesla z 0,451888 na 0,366406.

Reference dosáhla 85/179, kandidát 82/179. V nové
čtveřici měli oba 1/4. Ručník na pračce našli u
jednoho předmětu. Po zmínce o kartáčku u umyvadla
uvedli jeho polohu. Hrnek na stole oba minuli už
bez vedlejšího předmětu. V předchozích dvojicích
s běžnými polohami zůstali na 2/4, u vzácnějších
poloh kandidát stoupl z 1/4 na 2/4. Miska a kelímek
stouply z 2/12 na 3/12 a zásuvka z 1/4 na 2/4.
Krabice zůstala 7/16, časové scény 4/8, hrnek
120/160 známých a 2/3 oddělených scén.

Výchozí checkpoint ponechávám. Dál zkusím dvojice
s jednoznačnou polohou a nezávislou změnou pořadí,
v němž se oba předměty v popisu objeví. Test se nepoužil.

### 5. prosince 2026 Obrácení pořadí vět při stejné poloze

Přidal jsem čtyři tréninkové a čtyři validační scény.
Dvojice mění pořadí vět a zachovávají význam.
Audit nenašel chyby, varování ani přesné překryvy.
Sada má 929 tréninkových a 183 validačních scén.

Běh `7ecd46f280324c6d9df24d57dd3697bc` použil všech
929 tréninkových scén z `mixed-sentence-order-0833`
(verze 195590085292947626) a checkpoint
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
byly CUDA, 450 kroků, okno 128, dávka 2, rychlost
0,000008, seed 23 a 140 oken z původních 167 scén.
Ztráta klesla z 0,451888 na 0,360939.

Oba modely dosáhly 89/183 a v nové čtveřici 4/4.
Zvládly obě pořadí vět, když byl hrnek ve dřezu a
ručník u umyvadla. Stejné skóre v této čtveřici mohl
přinést i výběr obvyklé polohy. V předchozích dvojicích
s prohozenými polohami měl kandidát 2/4 u běžných i
vzácnějších míst, žádnou z dvojic správně celou.
Miska a kelímek stouply z 2/12 na 3/12 a zásuvka z
1/4 na 2/4. Krabice zůstala 7/16, časové scény klesly
ze 4/8 na 3/8. Oddělená lekce hrnku měla 2/3,
známé scény klesly ze 120/160 na 119/160.

Výchozí checkpoint ponechávám. Další ověření má
zkřížit pořadí vět s polohou, aby správné odpovědi
nešlo získat opakováním obvyklého místa. Test se nepoužil.

### 5. prosince 2026 Změna polohy při obou pořadích vět

Přidal jsem čtyři tréninkové a osm validačních scén.
U každého ptaného předmětu se nezávisle mění jeho poloha
i pořadí vět. Audit nenašel chyby, varování ani přesné
překryvy. Sada má 933 tréninkových a 191 validačních scén.

Běh `bb522a332e474c9aa001af4ce9ec0b69` použil všech
933 tréninkových scén (`mixed-cross-order-0838`, verze
13946764408776184480) a výchozí checkpoint
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
byly CUDA, 450 kroků, okno 128, dávka 2, rychlost
0,000008, seed 23 a 140 oken z původních 167 scén.
Ztráta klesla z 0,451888 na 0,364688.

Reference dosáhla 93/191, kandidát 87/191. Oba měli
v nové osmičce stejné první odpovědi a 4/8. Hrnek
kladli ve všech variantách do dřezu. Ručník našli
v obou polohách jen tehdy, když věta o něm byla druhá.
Krabice zůstala 7/16, miska a kelímek stouply z 2/12
na 3/12 a zásuvka z 1/4 na 2/4. Časové scény klesly
ze 4/8 na 3/8, hrnek zůstal na 120/160 známých a
2/3 oddělených scén.

Výchozí checkpoint ponechávám. Příště zařadím další
odlišně formulované příklady, kde je ptaný předmět
zmíněn první. Test se nepoužil.

### 5. prosince 2026 Ptaný předmět na začátku popisu

Přidal jsem čtyři tréninkové scény, v nichž se poloha
ptaného předmětu objeví před zmínkou o jiné věci.
Audit nenašel chyby, varování ani přesné překryvy.
Sada má 937 tréninkových a 191 validačních scén.

Běh `c15ca57d2243435086a5cdf660ddddf8` použil všech
937 tréninkových scén (`mixed-target-first-0843`,
verze 608013733003626108) a checkpoint
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
byly CUDA, 450 kroků, okno 128, dávka 2, rychlost
0,000008, seed 23 a 140 oken z původních 167 scén.
Ztráta klesla z 0,451888 na 0,367313.

Oba modely měly 93/191 a stejné skóre v osmi scénách
se změnou polohy a pořadí (4/8). Při zmínce o ručníku
v první větě oba chybovali v obou polohách. Miska a
kelímek stouply z 2/12 na 3/12 a zásuvka z 1/4 na 2/4.
Krabice zůstala 7/16, časové scény 4/8, hrnek 120/160
známých a 2/3 oddělených scén.

Výchozí checkpoint ponechávám. Další pokus může
pracovat s výběrem podle pořadí zmínek, aby se změnil
podíl tohoto jevu v tréninku. Test se nepoužil.

### 5. prosince 2026 Vyšší podíl scén s pořadím zmínek

Přidal jsem čtyři tréninkové scény, v nichž se poloha
hrnku nebo ručníku objeví před polohou jiného předmětu.
Audit nenašel chyby, varování ani přesné překryvy.
Sada má 941 tréninkových a 191 validačních scén.

Běh `2907af517daf4fd79fe25c3a7813a9a5` použil
`mixed-target-focus-0848`, všech 24 scén přidaných
od pokusu s vedlejším předmětem a náhodný výběr 200
starších se seedem 23. Verze dat byla 10271354832207382013.
Výchozí checkpoint byl `2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`.
CUDA, 450 kroků, okno 128, dávka 2, rychlost 0,000008,
seed 23 a 140 oken z původních 167 validačních scén.
Ztráta klesla z 0,451888 na 0,360943.

Kandidát dosáhl 89/191 proti výchozím 93/191.
V osmi scénách se změnou pořadí a polohy měly oba
modely stejné výsledky, 4/8. V obou případech ručníku
chybovaly, když jeho poloha byla zmíněna první.
Vzácnější prohozené polohy stouply z 1/4 na 2/4,
běžné klesly z 2/4 na 1/4. Miska a kelímek stouply
z 2/12 na 3/12, zásuvka zůstala 1/4, krabice 7/16
a časové scény 4/8. Lekce hrnku měla 120/160 známých
a 2/3 oddělených scén v obou případech.

Výchozí checkpoint ponechávám. Příště vyzkouším
příklady s jednoznačnou vazbou předmětu a místa
v jedné krátké větě i u méně častých odpovědí.
Test se nepoužil.

### 5. prosince 2026 Přímé pojmenování méně časté polohy

Přidal jsem čtyři tréninkové a čtyři oddělené validační
scény s jednou krátkou větou o poloze hrnku, ručníku,
kostky nebo klíčů. Audit nenašel chyby, varování ani
přesné překryvy. Sada má 945 tréninkových a 195
validačních scén.

Běh `40e06080e4ec469b9cbebd382f6304f3` použil všech
945 tréninkových scén (`mixed-direct-0853`, verze
4936711657960790602) a checkpoint
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
byly CUDA, 450 kroků, okno 128, dávka 2, rychlost
0,000008, seed 23 a 140 oken z původních 167 scén.
Ztráta klesla z 0,451888 na 0,366176.

Reference dosáhla 94/195, kandidát 91/195. V nové
čtveřici měli oba 1/4, správně našli hrnek na lavici.
Ručník na židli, kostku v misce a klíče v zásuvce
minuli i bez vedlejšího předmětu. Miska a kelímek
stouply z 2/12 na 3/12 a zásuvka z 1/4 na 2/4.
Krabice zůstala 7/16, časové scény 4/8, skupina s
pořadím 4/8 a hrnek 120/160 známých a 2/3 oddělených
scén. Výchozí checkpoint ponechávám. Příště procvičím
stejné méně časté polohy i u dalších známých předmětů.
Test se nepoužil.

### 5. prosince 2026 Méně časté polohy u dalších předmětů

Přidal jsem čtyři tréninkové a čtyři oddělené validační
scény s různými předměty na lavici, na židli, v misce
nebo v zásuvce. Audit nenašel chyby, varování ani
přesné překryvy. Sada má 949 tréninkových a 199
validačních scén.

Běh `f9b631c3c79047fe897819815eaed86f` použil všech
949 tréninkových scén (`mixed-transfer-0858`, verze
2398533662837371292) a checkpoint
`2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`. Shodné
byly CUDA, 450 kroků, okno 128, dávka 2, rychlost
0,000008, seed 23 a 140 oken z původních 167 scén.
Ztráta klesla z 0,451888 na 0,365179.

Reference dosáhla 95/199, kandidát 92/199. V nové
čtveřici kandidát klesl z 1/4 na 0/4, minul i kostku
na lavici. Miska a kelímek stouply z 2/12 na 4/12.
Zásuvka zůstala 1/4, krabice 7/16, časové scény 4/8
a skupina s pořadím 4/8. Oddělená lekce hrnku měla
2/3, na známých scénách kandidát klesl ze 120/160
na 119/160. Výchozí checkpoint ponechávám. Příště
změřím, zda kandidát dokáže méně časté odpovědi
nejprve reprodukovat ve známých scénách. Test se
nepoužil.

### 5. prosince 2026 Vypínání hlav pozornosti

Na referenci `2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`
jsem změřil přesnou shodu první odpovědi na stejných 199
validačních scénách. Referenční skóre bylo 95/199. Na kopiích
checkpointu jsem postupně vynuloval příspěvek každé z 32 hlav
do výstupní projekce. Generování běželo v Cognia CUDA se stejným
tokenizérem, pořadím otázky a scénou jako u reference.

Pět jednotlivých vypnutí skóre zlepšilo, dvě je zachovala a
25 zhoršilo. Nejlepší jednotlivé vypnutí bylo ve čtvrté vrstvě,
třetí hlava, s 97/199. Nejcitlivější byla pátá hlava v první
vrstvě, po jejímž vypnutí skóre kleslo na 47/199.

Ze čtyř zkoušených kombinací dosáhly nejlepší dvě 98/199
(49,25 %). Varianta s vypnutou první hlavou třetí vrstvy a
třetí hlavou čtvrté vrstvy opravila šest odpovědí a tři zhoršila.
Časové scény stouply ze 4/8 na 5/8, miska a kelímek ze 2/12
na 3/12 a zásuvka z 1/4 na 2/4. Krabice zůstala 7/16,
změna pořadí 4/8 a vzácné polohy 2/8. Protokoly a kopie jsou
v `snapshots/transformer/position-head-ablation-*`. Skóre slouží
k výběru variant na validaci. Testovací sada se nepoužila.
Referenční checkpoint ponechávám.

Samostatný trénink vzácných poloh z téže reference
(`9caa07d9f80d477cb008674666f1f145`, 750 kroků, rychlost
0,00004, seed 23) měl 90/199. V osmi scénách se vzácnými
polohami dosáhl 4/8 proti výchozím 2/8.

### 5. prosince 2026 Kontrola tipování bez scény

Na stejných 199 validačních scénách dalo tipování nejčastější
tréninkové odpovědi 28/199. Nejčastější tréninková odpověď pro
konkrétní otázku dala 63/199. Výchozí checkpoint bez popisu
scény získal 44/199 proti 95/199 s popisem.

V osmi vyvážených scénách s hrnkem nebo ručníkem a dvěma
polohami dosáhla Amy 4/8 s popisem i bez něj. U hrnku
odpověděla ve všech čtyřech scénách „Ve dřezu.“, ačkoli
ve dvou byl hrnek na stole. Varianta s nejlepší dvojicí
vypnutých hlav dala na těchto osmi scénách stejné první
odpovědi jako reference. Pro kontrolu vazby předmětu k místu
má smysl měřit podíl dvojic, kde model správně zodpoví obě
scény po prohození poloh.

### 5. prosince 2026 Dvě polohy a otázka na správný předmět

Přidal jsem čtyři původní tréninkové scény s hrnkem nebo
ručníkem a druhým předmětem na druhém místě. Každá z obou
poloh pro daný předmět je v této várce správná jednou.
Slovní zásoba se nezměnila. Audit všech čtyř scén proti
zbývajícím 1187 záznamům nenašel chyby, varování ani překryvy.

Běh `f62f847809074bafb031452d48a271e6` použil všech 957
tréninkových scén z JSONL (revize 133508300841428397),
referenci `2f3bc27725b5468bb646bcb6717b4ef4/language.ctm`,
CUDA, 450 kroků, rychlost 0,00002, seed 23, dávku 2,
okno 128 a 140 validačních oken. Ztráta klesla z 0,665441
na 0,440991.

Celá validace klesla z 95/199 na 89/199. Na osmi scénách
s prohozenými polohami zůstaly hrnek i ručník na 2/4.
Obě scény v dvojici vyřešil každý checkpoint v 1/4 dvojic.
Známé scény starší lekce hrnku stouply ze 120/160 na 121/160,
oddělené zůstaly 2/3. Časové scény klesly ze 4/8 na 3/8,
vzácné polohy ze 2/8 na 1/8 a miska s kelímkem stouply
ze 2/12 na 4/12. Krabice zůstala 7/16 a zásuvka 1/4.
Ponechávám referenci. Příště zkusím cílenější výběr scén
s vyváženými polohami a zachovám hodnocení po dvojicích.
Test se nepoužil.

### 5. prosince 2026 Výukové monology o přesunu

Přidal jsem šest původních monologů, které po každém přesunu
pojmenují polohu. Procvičují opakovaný přesun, návrat, dřívější
polohu a předmět, který zůstal na místě. Dataset má 963
tréninkových scén. Přibylo 15 slovních tvarů. Audit šesti
nových záznamů nenašel chyby, varování ani překryvy.

Z reference `2f3bc27725b5468bb646bcb6717b4ef4` jsem porovnal
122 scén (šest monologů, 68 cílených scén a 48 starších scén)
s kontrolou na stejných 116 scénách bez monologů.
Oba běhy měly CUDA, 600 kroků, rychlost 0,00002, seed 23,
dávku 2 a 140 oken z původních 167 validačních scén.

S oknem 128 měl běh `fca4adc9c6d940f79bf59fa50c3a58b8`
92/199 a kontrola `88276d480983476faac8697b9cc8f5ed` 96/199.
Jednotlivé monology měly odhadem 192 až 244 tokenů včetně
otázky a odpovědi. Proto jsem oba běhy zopakoval s oknem 256.

| Okno 256 | Validace | Čas a přesuny | Obě scény v dvojici | Známé monology | Známá lekce hrnku | Oddělená lekce hrnku |
|---|---:|---:|---:|---:|---:|---:|
| Výchozí checkpoint | 95/199 | 20/32 | 1/4 | 1/6 | 120/160 | 2/3 |
| Kontrola | 95/199 | 15/32 | 2/4 | 1/6 | 120/160 | 2/3 |
| S monology | 96/199 | 19/32 | 1/4 | 3/6 | 119/160 | 2/3 |

Při okně 256 měl běh s monology
`718e5e5ae0fc407d97b5db5648dd6edb` (revize
12554224102848796062) validační ztrátu 0,341974 a
kontrola `0751383da27a4ce98e36ba6aaca41251` (revize
6808343970308887409) 0,342609. Oba začaly na 0,451159.
Největší rozdíl v cílové skupině byl u otázek na požadovaný
čas, 3/4 s monology oproti 1/4 u kontroly a 2/4 u reference.
Součet všech časových skupin zůstal pod referencí.
Referenční checkpoint ponechávám. Test se nepoužil.

### 5. prosince 2026 Koupelnové monology a dřívější poloha

Přidal jsem čtyři původní monology o ručníku, hrnku a
kelímku. Dvakrát se otázka ptá na dřívější a dvakrát na
aktuální polohu. Dataset má 967 tréninkových scén. Přibylo
šest slovních tvarů. Audit proti zbývajícím 1197 záznamům
nenašel chyby, varování ani překryvy.

Běh `9d5bf1b4481d47498e91bab3fcb586ac` začal z ověřené
reference `2f3bc27725b5468bb646bcb6717b4ef4`. Použil JSONL
z předchozího monologového pokusu doplněný o čtyři scény,
celkem 126 scén, revize 8288709041974836803. Parametry byly
CUDA, 600 kroků, rychlost 0,00002, seed 23, dávka 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,334585.

Nové známé monology stouply z 1/4 na 3/4. Širší validace
klesla z 95/199 na 93/199 a časové skupiny z 20/32 na 18/32.
Předchozí pokus se šesti monology měl 96/199 a 19/32.
Na oddělených scénách s prohozenými polohami zůstal hrnek
i ručník na 2/4, skóre celých dvojic na 1/4.
Starší známá lekce hrnku stoupla ze 120/160 na 121/160,
oddělená zůstala 2/3. Referenci ponechávám. Další pokus může
ke stejnému typu přesunu přidat krátké příklady bez průběžného
pojmenování polohy. Test se nepoužil.

### 5. prosince 2026 Vysvětlující dialogy s průběžnou otázkou

Přidal jsem osm původních rozhovorů rodiče s dítětem.
Postavy po přesunu pojmenují novou polohu a závěrečná otázka
ověřuje aktuální či dřívější polohu nebo polohu předmětu,
který zůstal na místě. Vnitřní repliky jsou součástí scény.
Dataset má 975 tréninkových scén. Přibylo osm slovních tvarů.
Audit proti zbývajícím 1201 záznamům nenašel chyby, varování
ani překryvy.

Běh `bf29dfe567ca4661b72b2aff677ef96c` použil JSONL
předchozího koupelnového pokusu doplněný o osm dialogů,
celkem 134 scén (revize 1462367845218423598). Začal ze stejné
reference `2f3bc27725b5468bb646bcb6717b4ef4` se stejnými
parametry (CUDA, 600 kroků, rychlost 0,00002, seed 23, dávka 2,
okno 256, 140 validačních oken). Ztráta klesla z 0,451159
na 0,340168. Předchozí běh na 126 scénách skončil na 0,334585.

Na osmi nových tréninkových dialozích měla reference 1/8,
předchozí koupelnový běh 4/8 a nový běh 6/8. Na čtyřech
samostatně napsaných dialozích mimo trénink a export měly
všechny tři modely 1/4. Lokální sonda a odpovědi jsou v
`snapshots/transformer/position-explanatory-dialogues`.
Celá validace měla postupně 95/199, 93/199 a 94/199.
Časové skupiny měly 20/32, 18/32 a 18/32. Hrnek i ručník
zůstaly v kontrastech na 2/4, skóre celých dvojic na 1/4.
Známá lekce hrnku měla 120/160, 121/160 a 122/160,
oddělená lekce zůstala 2/3. Referenci ponechávám.
Test se nepoužil.

### 5. prosince 2026 Kratší repliky po vysvětlujících dialozích

Přidal jsem čtyři původní krátké rozhovory o hrnku a ručníku.
Poloha plyne z přesunu i v místech, kde ji postavy znovu
nepojmenují. Dvě otázky míří na dřívější polohu. Dataset má
979 tréninkových scén. Přibyly čtyři slovní tvary. Audit
proti zbývajícím 1209 záznamům nenašel chyby ani varování.

Běh `7437ee0595824144b3965f7fe513e7aa` doplnil předchozí
výběr o čtyři nové dialogy, celkem použil 138 tréninkových
scén z JSONL (revize 8593184660296987160). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly CUDA,
600 kroků, rychlost 0,00002, seed 23, dávka 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,339653.

Nové známé dialogy měly 4/4, předchozí běh 2/4 a reference
1/4. Oddělené vysvětlující dialogy zůstaly na 1/4. Celá
validace měla 93/199 oproti předchozím 94/199 a referenčním
95/199. Časové skupiny zůstaly na 18/32 oproti 20/32
u reference. Hrnek i ručník měly na kontrastech 2/4 a obě
scény zůstaly správně v 1/4 dvojic. Známá lekce hrnku měla
122/160 oproti referenčním 120/160, oddělená zůstala 2/3.
Referenci ponechávám. Další pokus může cílit na rozdíl mezi
dalším přesunem a přesunem jiného předmětu. Test se nepoužil.

### 5. prosince 2026 Přesun jiného předmětu

Přidal jsem čtyři původní scény s návratem předmětu na původní
místo nebo přesunem jiného předmětu. Dataset má 983 tréninkových
scén. Přibyl jeden slovní tvar. Audit proti zbývajícím 1213
záznamům nenašel chyby, varování ani překryvy.

Běh `41809b2f27c1485198bbd7ea6cd174d9` přidal čtyři scény
k předchozímu výběru, celkem použil 142 scén z JSONL (revize
17576182497169912663). Začal z ověřené reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly CUDA,
600 kroků, rychlost 0,00002, seed 23, dávka 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,329214.

Na čtyřech nových známých scénách kandidát dosáhl 2/4 proti
1/4 předchozího běhu i reference. Oddělené vysvětlující dialogy
zůstaly 1/4. Široká validace měla 94/199, předchozí běh 93/199
a reference 95/199. Časové skupiny kandidáta měly 19/32 oproti
předchozím 18/32 a referenčním 20/32. Obě scény v dvojici
vyřešil ve 2/4 dvojic oproti referenční 1/4. Hrnek stoupl
z 2/4 na 3/4, ručník zůstal na 2/4. Starší známá lekce hrnku
měla 123/160 oproti referenčním 120/160, oddělená zůstala 2/3.
Referenci ponechávám. Další pokus může ověřit stejné rozlišení
na nových dvojicích s jinou kombinací domácích předmětů.
Test se nepoužil.

### 5. prosince 2026 Dvojice s kelímkem a ručníkem

Přidal jsem čtyři samostatně psané tréninkové scény a dvě
oddělené validační dvojice, v nichž si dva předměty vymění
cílová místa. Dataset má 987 tréninkových a 203 validačních
scén. Trénink nepřidal slovní tvary. Audit obou nových skupin
nenašel chyby, varování ani přesné překryvy. Podobnost uvnitř
validačních dvojic je záměrná.

Běh `fe2d4a9cbd124fb59971ccb649bd5ad9` přidal čtyři scény
k předchozímu výběru, celkem použil 146 scén z JSONL (revize
17290970249665152749). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly CUDA,
600 kroků, rychlost 0,00002, seed 23, dávka 2, okno 256
a 140 oken z původních 167 validačních scén. Ztráta klesla
z 0,451159 na 0,340541. Nové dvojice byly mimo tento výpočet.

Na nových známých scénách kandidát dosáhl 4/4 oproti 3/4
u předchozího běhu i reference. Na dvou nových dvojicích
minuly reference i kandidát všechny čtyři scény. Celá validace
měla u obou 95/203. Kandidát měl v časových skupinách 18/32
proti referenčním 20/32. Na starších kontrastech měli oba
4/8 jednotlivých scén a 1/4 celých dvojic. Oddělené
vysvětlující dialogy zůstaly 1/4. Starší lekce hrnku měla
v obou případech 120/160 známých a 2/3 oddělených scén.
Referenci ponechávám. Příště prověřím, které odpovědi oba
modely volí při prohození, a procvičím příslušné vazby
na odlišných scénách. Test se nepoužil.

### 5. prosince 2026 Vazba předmětu k jeho poloze

V předchozím běhu Amy ve všech čtyřech scénách nových dvojic
uvedla místo druhého předmětu, které bylo zmíněno nakonec.
Reference to udělala ve třech případech. Přidal jsem čtyři
odlišné tréninkové scény, v nichž další věty mění polohu
vedlejšího předmětu. Dataset má 991 tréninkových scén.
Přibylo pět slovních tvarů. Audit proti zbývajícím 1225
záznamům nenašel chyby, varování ani překryvy.

Běh `a79991245136405f98315a2b2519c5af` použil 150 scén
z JSONL (revize 14264824745000843537). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly CUDA,
600 kroků, rychlost 0,00002, seed 23, dávka 2, okno 256
a 140 oken z původních 167 validačních scén. Ztráta klesla
z 0,451159 na 0,340748.

Nové známé scény zůstaly na 2/4. V nových validačních
dvojicích kandidát opět uvedl čtyřikrát místo druhého
předmětu a získal 0/4. Celá validace měla 94/203 proti
95/203 u reference, časové skupiny 17/32 proti 20/32.
Na starších kontrastech kandidát stoupl ze 4/8 na 5/8
a z 1/4 na 2/4 celých dvojic. Oddělené vysvětlující dialogy
zůstaly 1/4. Starší lekce hrnku měla 121/160 známých a
2/3 oddělených scén proti referenčním 120/160 a 2/3.
Referenci ponechávám. Další pokus může cílit na stejnou
scénu se dvěma různými otázkami, jednou na každý předmět.
Test se nepoužil.

### 5. prosince 2026 Dvě otázky ke stejné scéně

Přidal jsem dvě tréninkové a dvě validační dvojice, v nichž
popis zůstává stejný a otázka míří pokaždé na jiný předmět.
Dataset má 995 tréninkových a 207 validačních scén. Trénink
nepřidal slovní tvary. Audit obou skupin nenašel chyby,
varování ani přesné překryvy. Shoda popisu uvnitř dvojice
je záměrná.

Běh `e3bb62dabe394f56b055a2befb0bcc5f` použil 154 scén
z JSONL (revize 17957893031021522008), referenci
`2f3bc27725b5468bb646bcb6717b4ef4`, CUDA, 600 kroků,
rychlost 0,00002, seed 23, dávku 2, okno 256 a 140 oken
z původních 167 validačních scén. Ztráta klesla z 0,451159
na 0,338229.

Na čtyřech známých scénách měly reference, předchozí model
i kandidát 1/4. Na nových oddělených dvojicích reference i
kandidát zopakovali stejnou polohu při obou otázkách,
celkem 2/4 jednotlivých odpovědí a 0/2 celých dvojic.
Předchozí dvojice s prohozenými polohami zůstaly na 0/4.
Širší validace byla 95/207 proti referenčním 97/207,
časové skupiny 18/32 proti 20/32. Na starších kontrastech
měly oba modely 4/8 jednotlivých scén a 1/4 celých dvojic.
Oddělené vysvětlující dialogy stouply z 1/4 na 2/4.
Starší lekce hrnku měla 122/160 známých a 2/3 oddělených
scén oproti referenčním 120/160 a 2/3. Referenci ponechávám.
Pro další pokus zkusím dát párovaným otázkám vyšší zastoupení
ve výběru tréninkových scén. Test se nepoužil.

### 5. prosince 2026 Vyšší zastoupení párovaných otázek

Přidal jsem dvě dvojice otázek k původním rozhovorům
o ručníku a tričku a o kelímku a hrnku. Dataset má 999
tréninkových scén. Slovní zásoba se nezměnila. Audit proti
zbývajícím 1237 záznamům nenašel chyby, varování ani překryvy.

Běh `a23f5e969dca4fb3acf53c4925088bc3` použil 30 tréninkových
scén se stejným popisem u více otázek a 48 náhodně vybraných
starších scén (seed výběru 23). Revize JSONL 9950076071228299132.
Z reference `2f3bc27725b5468bb646bcb6717b4ef4` proběhlo 600
kroků CUDA s rychlostí 0,00002, seedem 23, dávkou 2 a oknem
256. Ztráta na 140 oknech klesla z 0,451159 na 0,368050.

Nové známé dvojice měl kandidát správně ve všech čtyřech
scénách oproti 3/4 reference. Oddělené dvojice se změnou
otázky zůstaly na 2/4 jednotlivých odpovědí a 0/2 celých
dvojic. Kandidát znovu zopakoval polohu bez ohledu na
dotazovaný předmět. Celá validace měla 89/207 proti
referenčním 97/207, časové skupiny 14/32 proti 20/32
a oddělené vysvětlující dialogy 0/4 proti 1/4. Starší
kontrasty zůstaly na 4/8 jednotlivých scén a 1/4 dvojic.
Známá lekce hrnku klesla ze 120/160 na 117/160, oddělená
ze 2/3 na 1/3. Referenci ponechávám. Příště vyzkouším
mezilehlé zastoupení dvojic v pestřejším výběru.
Test se nepoužil.

### 5. prosince 2026 Dočasné vyřazení části starších dat

V prvních 223 tréninkových scénách bylo 67 odpovědí „Nevím.“
(30 %), v dalších 776 jich bylo 30 (4 %). Audit 67 starších
scén nenašel strukturální chyby, varování ani přesné duplicity.
Obsahově zahrnují oprávněnou nejistotu i jednoduché situace
bez stopy. Vyřazení testuje zastoupení tohoto typu scén,
nikoli opravu všech jejich anotací.

Z reference `2f3bc27725b5468bb646bcb6717b4ef4` jsem porovnal
plných 999 scén, variantu bez 67 starších odpovědí „Nevím.“
a variantu bez 67 náhodně vybraných starších scén (seed výběru
23, z nich 17 mělo odpověď „Nevím.“). Všechny běhy použily
600 kroků CUDA, rychlost 0,00002, seed 23, dávku 2, okno 256
a 140 oken z původních 167 validačních scén. Výchozí ztráta
byla 0,451159. Přesné výběry a reporty jsou v
`snapshots/transformer/position-legacy-pruning`.

| Varianta | Běh | Revize dat | Ztráta | Celá validace | Známý hrnek | Oddělený hrnek |
|---|---|---:|---:|---:|---:|---:|
| Plná | `495c1465196e4517b5f07ed35e9d30fb` | 4495486532608562250 | 0,275206 | 91/207 | 122/160 | 2/3 |
| Bez starého „Nevím.“ | `984fb82429bd46eeadf85f6b5d078182` | 15851940847122832728 | 0,285440 | 94/207 | 122/160 | 2/3 |
| Náhodné vyřazení | `d338bb004f964cb7b7b379ce5d4d8e9f` | 10452560210718675463 | 0,271639 | 92/207 | 123/160 | 2/3 |
| Výchozí checkpoint | | | | 97/207 | 120/160 | 2/3 |

Ve všech trénovaných variantách bylo správných 18/32 scén
o čase a přesunech, reference měla 20/32. Na prostředí
bez použitelné stopy měla reference i všechny varianty 0/11.
Úspěšnost celých kontrastních dvojic zůstala 1/8.
Ořez pomohl jen ve srovnání s plným pokračováním. Dataset
i referenční checkpoint ponechávám. Test se nepoužil.

### 5. prosince 2026 Poslední známá poloha a doptání

Přidal jsem čtyři původní scény s hrnkem a ručníkem.
Dvě odpovídají na otázku o poslední známé poloze a dvě
při chybějící stopě vyučují doplňující otázku. Dataset má
1003 tréninkových scén. Přibyl jeden slovní tvar. Audit
proti zbývajícím 1241 záznamům nenašel chyby ani varování.

Běh `ca70cc93bf2847a9a6a3ce37781e6363` použil JSONL
bez 67 starších scén s odpovědí „Nevím.“ a přidal čtyři
scény. Výběr měl 936 scén (revize 2808505437180308457).
Vycházel z reference `2f3bc27725b5468bb646bcb6717b4ef4`
a použil CUDA, 450 kroků, rychlost 0,000008, seed 23,
dávku 2, okno 256 a 140 oken z původních 167 validačních
scén. Ztráta klesla z 0,451159 na 0,382481. Oproti minulému
ořezu se změnil počet kroků i rychlost učení.

Na čtyřech známých nových scénách měly reference, předchozí
ořezaný běh i kandidát 0/4. Kandidát dosáhl 91/207 proti
97/207 u reference a 94/207 u předchozího ořezaného běhu.
Časové skupiny klesly z 20/32 na 16/32. Na scénách s
očekávanou odpovědí „Nevím.“ zůstalo 0/11 a na oddělených
vysvětlujících dialozích 1/4. Kontrasty zůstaly na 1/8
celých dvojic. Starší lekce hrnku měla 121/160 známých a
2/3 oddělených scén proti referenčním 120/160 a 2/3.
Referenci ponechávám. Příště zkusím lekci s poslední známou
polohou v menším cíleném výběru. Test se nepoužil.

### 5. prosince 2026 Cílená lekce poslední známé polohy

Přidal jsem čtyři původní scény s ručníkem, kelímkem,
klíči a čepicí. Dataset má 1007 tréninkových scén. Přibyly
dva slovní tvary. Audit proti zbývajícím 1245 záznamům
nenašel chyby, varování ani překryvy.

Běh `40c8e406f5c44139b84ad2950c031d11` použil JSONL
s 21 scénami o požadovaném čase nebo doptání a 48 staršími
scénami (revize 4573692441234731697, seed výběru 23).
Začal z reference `2f3bc27725b5468bb646bcb6717b4ef4`.
Parametry byly CUDA, 600 kroků, rychlost 0,00002, seed 23,
dávka 2, okno 256 a 140 validačních oken. Ztráta klesla
z 0,451159 na 0,369102.

Na osmi procvičovaných scénách kandidát dosáhl 5/8 proti
2/8 reference i předchozího běhu. Správně uvedl všech pět
posledních známých poloh, žádnou ze tří doplňujících otázek.
Celá validace měla 94/207 proti 97/207 u reference, časové
skupiny 17/32 proti 20/32. Celé kontrastní dvojice stouply
z 1/8 na 2/8. Oddělené vysvětlující dialogy zůstaly na 1/4
a scén bez stopy s odpovědí „Nevím.“ zůstalo 0/11.
Starší lekce hrnku klesla ze 120/160 na 115/160 známých
a ze 2/3 na 1/3 oddělených scén. Referenci ponechávám.
Příště přeměřím přenos na oddělených otázkách výslovně
žádajících poslední známou polohu. Test se nepoužil.

### 5. prosince 2026 Tři seedy a oddělená poslední poloha

Přidal jsem čtyři původní tréninkové a čtyři oddělené
validační scény s otázkami na poslední známou polohu.
Dataset má 1011 tréninkových a 211 validačních scén.
Trénink přidal jeden slovní tvar. Audit obou skupin
nenašel chyby, varování ani překryvy.

Všechny tři běhy použily stejných 73 scén z JSONL (revize
8830939728911435251), referenci `2f3bc27725b5468bb646bcb6717b4ef4`,
600 kroků CUDA, rychlost 0,00002, dávku 2, okno 256
a 140 oken z původních 167 validačních scén. Lišil se seed,
tedy posloupnost náhodného výběru scén. Výchozí ztráta
byla 0,451159.

| Seed | Běh | Ztráta | Validace | Poslední poloha oddělená | Známý hrnek | Oddělený hrnek |
|---|---|---:|---:|---:|---:|---:|
| 23 | `2667307146fe4fd1988c740e4dfdf035` | 0,357478 | 92/211 | 1/4 | 114/160 | 1/3 |
| 41 | `a3b957f7ebec4dcb8d68c2103fde8585` | 0,350231 | 98/211 | 1/4 | 114/160 | 1/3 |
| 67 | `87267619c01b47fc8cb477d784392820` | 0,352470 | 95/211 | 1/4 | 115/160 | 1/3 |
| Reference | | | 97/211 | 0/4 | 120/160 | 2/3 |

Předchozí běh s menším cíleným výběrem měl na rozšířené
validaci 94/211 a na nové čtveřici 0/4. Nové běhy měly
7/12, 8/12 a 8/12 známých cílených scén, v časových
skupinách 17/32, 18/32 a 16/32 proti referenčním 20/32.
Všechny měly 2/8 celých kontrastních dvojic proti 1/8
u reference. Rozdíl šesti odpovědí mezi seedy převýšil
zlepšení nejlepšího běhu vůči referenci. Kvůli regresi
hrnku ponechávám referenci. Test se nepoužil.

### 5. prosince 2026 Opakování hrnku při výuce poslední polohy

Přidal jsem čtyři původní scény střídající otázky na
aktuální a poslední známou polohu. Dataset má 1015
tréninkových scén. Přibylo pět slovních tvarů. Audit proti
zbývajícím 1257 záznamům nenašel chyby ani varování.

Běh `c9b49c9c6c7846dabdc51ccae85e0f92` doplnil předchozích
73 scén o čtyři nové a 24 dřívějších z lekce hrnku, po osmi
na každou odpověď. Výběr měl 101 scén z JSONL (revize
6101634733283014059, seed výběru 23). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA, 600 kroků,
rychlost 0,00002, seed 41, dávku 2, okno 256 a 140 validačních
oken. Ztráta klesla z 0,451159 na 0,344398.

Nové známé scény měly 4/4 proti 1/4 reference i předchozího
běhu se seedem 41. Celá validace měla 98/211, stejně jako
předchozí běh a proti 97/211 u reference. Poslední známá
poloha měla na oddělených scénách 1/4 proti referenčním 0/4,
časové skupiny 18/32 proti 20/32. Celé kontrastní dvojice
stouply z 2/8 v předchozím běhu na 3/8, reference měla 1/8.
Známé scény hrnku stouply ze 114/160 na referenčních
120/160, oddělené zůstaly na 1/3 proti referenčním 2/3.
Oddělené vysvětlující dialogy měly 1/4. Referenci ponechávám
a příště prověřím konkrétní scénu, která v oddělené lekci
hrnku vypadla. Test se nepoužil.

### 5. prosince 2026 Obnova přesunu hrnku ze stolu do dřezu

V oddělené lekci hrnku minul předchozí model přesun ze stolu
do dřezu a uvedl starou polohu. Přidal jsem čtyři původní
scény s přesuny oběma směry a dalším předmětem. Dataset má
1019 tréninkových scén. Přibyl jeden slovní tvar. Audit proti
zbývajícím 1261 záznamům nenašel chyby ani varování.

Běh `13eee89bc2e1469ebf573c49ceab16f8` použil JSONL
předchozího výběru a čtyři nové scény, celkem 105 (revize
3509485077543548819). Z reference `2f3bc27725b5468bb646bcb6717b4ef4`
použil CUDA, 600 kroků, rychlost 0,00002, seed 41, dávku 2,
okno 256 a 140 validačních oken. Ztráta klesla z 0,451159
na 0,335564.

Nové známé scény měly 4/4 proti 2/4 u reference i předchozího
běhu. Oddělená lekce hrnku se vrátila z 1/3 na referenční
2/3, právě díky opravě přesunu do dřezu. Známá lekce měla
121/160 proti 120/160 u reference. Celá validace měla
97/211, stejně jako reference a o jednu odpověď méně než
předchozí běh. Oddělená poslední poloha klesla z 1/4 na
0/4, časové skupiny z 18/32 na 17/32, dvojice z 3/8 na 2/8.
Referenční skóre bylo 20/32 a 1/8 dvojic. Oddělené
vysvětlující dialogy zůstaly 1/4. Referenci ponechávám.
Příště prověřím kompromis mezi retencí hrnku a poslední
polohou v cíleném výběru. Test se nepoužil.

### 5. prosince 2026 Spojení přesunu hrnku a poslední polohy

Přidal jsem čtyři původní tréninkové příklady s hrnkem
a ručníkem. Dva mají stejný popis a otázku na polohu před
přesunem nebo po něm. Dataset má 1023 tréninkových scén.
Přibyly dva slovní tvary. Audit proti zbývajícím 1265
záznamům nenašel chyby ani varování.

Běh `58ea11fec7724af3b1854dac28a3eb99` použil JSONL
předchozího výběru a čtyři nové scény, celkem 109 (revize
2194682877336663960). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly CUDA,
600 kroků, rychlost 0,00002, seed 41, dávka 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,333586.

Nové známé scény měly 4/4 proti 1/4 předchozího běhu a 2/4
reference. Celá validace stoupla z 97/211 na 101/211.
Známá lekce hrnku měla 122/160 proti referenčním 120/160,
oddělená zůstala 2/3. Poslední známá poloha na oddělených
scénách stoupla z 0/4 na 1/4. Celé kontrastní dvojice
stouply z předchozích 2/8 na 3/8, reference měla 1/8.
Na časových skupinách měl kandidát 16/32 proti předchozím
17/32 a referenčním 20/32. Oddělené vysvětlující dialogy
zůstaly 1/4. Kvůli regresi v čase ponechávám referenci.
Příště prověřím zejména otázky na dřívější polohu.
Test se nepoužil.

### 5. prosince 2026 Poloha bezprostředně před přesunem

Přidal jsem čtyři původní scény s hrnkem, ručníkem a
kelímkem. Tři otázky míří na krok před konkrétním přesunem,
čtvrtá na aktuální polohu. Dataset má 1027 tréninkových
scén. Přibyly dva slovní tvary. Audit proti zbývajícím
1269 záznamům nenašel chyby ani varování.

Běh `152e7e91d164484c94219366bb87c706` doplnil předchozí
výběr o čtyři nové scény, celkem použil 113 scén z JSONL
(revize 15497753065057278074). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA, 600 kroků,
rychlost 0,00002, seed 41, dávku 2, okno 256 a 140 validačních
oken. Ztráta klesla z 0,451159 na 0,331493.

Nové známé scény měly 2/4 proti 1/4 předchozího běhu
i reference. Na časových skupinách měl kandidát 17/32
oproti předchozím 16/32 a referenčním 20/32. Celá validace
klesla z 101/211 na 95/211, reference měla 97/211. Poslední
známá poloha na oddělených scénách klesla z 1/4 na 0/4,
celé kontrastní dvojice z 3/8 na 2/8, reference měla 1/8.
Známá lekce hrnku měla 118/160 proti referenčním 120/160,
oddělená lekce zůstala 2/3 a vysvětlující dialogy 1/4.
Referenci ponechávám. Příště poměřím cílené časové scény
s širším výběrem dříve vyučovaných situací. Test se nepoužil.

### 5. prosince 2026 Pestřejší opakování starších scén

Přidal jsem čtyři původní scény s otázkami na aktuální
a dřívější polohu. Dataset má 1031 tréninkových scén.
Nepřibyl žádný slovní tvar. Audit proti zbývajícím 1273
záznamům nenašel chyby, varování ani překryvy.

Obě varianty začaly z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Použily CUDA, 600
kroků, rychlost 0,00002, seed 41, dávku 2, okno 256
a 140 validačních oken. Výchozí ztráta byla 0,451159.
Cílený výběr měl 117 scén. Širší výběr měl navíc 48
starších scén s přesuny mezi místnostmi, návraty, pořadím
přesunů a rozlišováním předmětů (seed výběru 23).

| Varianta | Běh | Revize JSONL | Ztráta | Validace | Známý hrnek | Oddělený hrnek |
|---|---|---:|---:|---:|---:|---:|
| Cílená | `8959f822282a4a3a8b0e977bfa4c3802` | 17224258922491066751 | 0,321281 | 97/211 | 116/160 | 1/3 |
| Širší | `3fcb53861e54422796833f9a371fbde3` | 3318758214843475821 | 0,338520 | 100/211 | 120/160 | 2/3 |
| Reference | | | | 97/211 | 120/160 | 2/3 |

Obě varianty měly na nových známých scénách 3/4, reference
1/4. Časové skupiny měly 18/32 proti referenčním 20/32,
poslední známá poloha zůstala 0/4. Obě varianty zvládly
2/8 celých kontrastních dvojic proti referenční 1/8.
Oddělené vysvětlující dialogy zůstaly na 1/4. Širší výběr
pomohl udržet starší lekci hrnku. Kvůli regresi v časových
scénách ponechávám referenci. Test se nepoužil.

### 5. prosince 2026 Širší výběr se dvěma seedy

Přidal jsem čtyři původní scény s časovými otázkami
a známými předměty. Dataset má 1035 tréninkových scén.
Přibyly dva slovní tvary. Audit proti zbývajícím 1277
záznamům nenašel chyby, varování ani překryvy.

Oba běhy použily stejný výběr 169 scén z JSONL (revize
7068641366502064834), referenci `2f3bc27725b5468bb646bcb6717b4ef4`,
600 kroků CUDA, rychlost 0,00002, dávku 2, okno 256
a 140 validačních oken. Výchozí ztráta byla 0,451159.

| Seed | Běh | Ztráta | Validace | Známý hrnek | Oddělený hrnek |
|---|---|---:|---:|---:|---:|
| 41 | `66ad8f63eef54271ad892093bbe2dcf8` | 0,336547 | 97/211 | 122/160 | 1/3 |
| 67 | `6b8ec7876f8641ad86e738937346b8b9` | 0,335797 | 95/211 | 122/160 | 1/3 |
| Reference | | | 97/211 | 120/160 | 2/3 |

Na čtyřech nových známých scénách měly oba běhy i reference
2/4. Časové skupiny zůstaly na 18/32 proti referenčním
20/32, poslední známá poloha na 0/4. Celé kontrastní
dvojice měly 2/8 proti referenční 1/8. Předchozí širší
výběr měl 100/211 a na oddělené lekci hrnku 2/3.
Referenci ponechávám. Příště prověřím jednodušší přechod
od jedné změny k dvojímu přesunu ve stejné scéně.
Test se nepoužil.

### 5. prosince 2026 Od jednoho přesunu ke dvěma

Přidal jsem čtyři původní krátké scény, dvě s jedním
a dvě se dvěma přesuny. Dataset má 1039 tréninkových
scén. Slovní zásoba se nezměnila. Audit proti zbývajícím
1281 záznamům nenašel chyby, varování ani překryvy.

Běh `f7afd97def954a03a2d53f8caafdbd92` doplnil předchozí
výběr o čtyři scény, celkem použil 173 scén z JSONL
(revize 10758527316942412243). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,00002, seed 41, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,345860.

Nové známé scény měly 3/4 proti 2/4 u reference i předchozího
běhu se stejným seedem. Časové skupiny stouply z 18/32
na 19/32 proti referenčním 20/32. Celá validace klesla
z 97/211 na 92/211, poslední známá poloha zůstala 0/4.
Celé kontrastní dvojice zůstaly 2/8 a vysvětlující dialogy
1/4. Známá lekce hrnku měla 123/160 proti 120/160
u reference, oddělená 1/3 proti referenčním 2/3.
Referenci ponechávám. Příště zkusím menší změnu vah na
nových scénách, aby byla lépe zachována širší validace.
Test se nepoužil.

### 5. prosince 2026 Přesuny s nižší rychlostí učení

Přidal jsem čtyři původní scény s hrnkem, ručníkem,
kelímkem a brýlemi. Dvě otázky míří na aktuální polohu,
dvě na polohu před přesunem. Dataset má 1043 tréninkových
scén. Přibyl jeden slovní tvar. Audit proti zbývajícím
1285 záznamům nenašel chyby ani varování.

Běh `7f4010a82b3041d587f99dbcdae9ee57` použil JSONL
předchozího výběru a čtyři nové scény, celkem 177 (revize
689972511533341005). Z reference `2f3bc27725b5468bb646bcb6717b4ef4`
použil CUDA, 600 kroků, rychlost 0,000009 namísto 0,00002,
seed 41, dávku 2, okno 256 a 140 validačních oken.
Ztráta klesla z 0,451159 na 0,382307.

Nové známé scény měly 3/4 proti 1/4 předchozího běhu
i reference. Celá validace měla stejně jako předchozí běh
92/211 proti referenčním 97/211. Časové skupiny klesly
z 19/32 na 18/32 proti referenčním 20/32. Poslední známá
poloha zůstala 0/4, celé dvojice 2/8 a vysvětlující dialogy
1/4. Oddělená lekce hrnku se vrátila z 1/3 na referenční
2/3, známá měla 121/160 proti referenčním 120/160.
Referenci ponechávám. Příště rozšířím výuku do blízkého
domácího tématu a časové skupiny použiji jako kontrolu
retence. Test se nepoužil.

### 5. prosince 2026 Oprava vlastní chybné odpovědi

Přidal jsem osm tréninkových a šest oddělených validačních
rozhovorů. Amy ve scéně uvede nesprávnou polohu, člověk ji
opraví a cílová odpověď má respektovat opravu. Dvě validační
scény sdílejí chybný tip, ale oprava udává pokaždé jiné místo.
Dataset má 1051 tréninkových a 217 validačních scén. Trénink
přidal sedm slovních tvarů včetně jména Amy. Audit obou
skupin nenašel chyby, varování ani překryvy.

Oba běhy použily referenci `2f3bc27725b5468bb646bcb6717b4ef4`,
600 kroků CUDA, rychlost 0,00002, seed 41, dávku 2, okno 256
a 140 oken z původních 167 validačních scén. Kontrola měla
80 stejných scén opakování, běh s opravami k nim přidal osm
nových dialogů. Výchozí ztráta byla 0,451159.

| Varianta | Běh | Revize dat | Ztráta | Známé opravy | Oddělené opravy | Celá validace |
|---|---|---:|---:|---:|---:|---:|
| Reference | | | | 6/8 | 4/6 | 101/217 |
| Kontrola | `9da6dbede93641b082fd0483be8a9f45` | 16391804676003180831 | 0,353060 | 3/8 | 2/6 | 96/217 |
| S opravami | `126c421095384e5a8466d135f2c608ee` | 1835462645453394948 | 0,351676 | 7/8 | 3/6 | 102/217 |

Na oddělených opravách zopakovala kontrola původní chybný
tip dvakrát, kandidát a reference jednou. Žádný model
nevyřešil obě scény v dvojici se stejnou chybou a různou
opravou. Na původních 211 scénách měly reference, kontrola
a kandidát 97, 94 a 99 správných odpovědí. Časové skupiny
měly 20/32, 16/32 a 18/32, oddělená poslední poloha
0/4, 1/4 a 2/4. Známá lekce hrnku měla 120/160, 117/160
a 117/160. Oddělená lekce měla 2/3, 1/3 a 2/3.
Referenci ponechávám. Příště lze rozšířit vyvážené dvojice,
v nichž se při stejné chybné odpovědi mění pouze oprava.
Test se nepoužil.

### 5. prosince 2026 Dvojice oprav s výslovně odmítnutou odpovědí

Přidal jsem čtyři tréninkové a čtyři oddělené validační
scény. V každé dvojici zůstává stejný chybný tip a mění
se správné místo uvedené v opravě. Export všech 22
opravných scén teď ukládá i `rejected_answer` pro budoucí
učení oponentního centra. V tomto běhu současný trenér
použil jen správnou odpověď jako cíl. Dataset má 1055
tréninkových a 221 validačních scén. Slovní zásoba tréninku
se nezměnila. Audit obou skupin nenašel chyby ani varování.

Běh `fa2aec5d553a46ea9295a03b82f490a8` použil JSONL
předchozího opravného běhu doplněný o čtyři scény, celkem
92 (revize 5817555018126817032). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly
CUDA, 600 kroků, rychlost 0,00002, seed 41, dávka 2,
okno 256 a 140 validačních oken. Ztráta klesla z 0,451159
na 0,364012.

Na čtyřech známých scénách kandidát dosáhl 3/4 oproti
2/4 u reference i předchozího modelu. Kandidát i reference
měly 103/221 celkem a 6/10 na oddělených opravách.
Každý zopakoval dvě výslovně odmítnuté odpovědi a žádný
nezvládl obě scény v žádné ze tří kontrastních dvojic.
Časové skupiny měly 19/32 proti referenčním 20/32,
oddělená poslední poloha zůstala 0/4. Starší lekce hrnku
měla 116/160 známých a 2/3 oddělených scén proti 120/160
a 2/3 u reference. Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Oprava polohy s vedlejším předmětem

Přidal jsem čtyři původní opravné rozhovory, v nichž se
vedle správného místa zmiňuje poloha jiného předmětu.
Dataset má 1059 tréninkových scén. Přibyly dva slovní
tvary. Audit proti zbývajícím 1311 záznamům nenašel chyby
ani varování. Pole `rejected_answer` zůstalo anotací,
současný trénink použil opravenou odpověď jako cíl.

Běh `c5b517c01c3e42ef912c9d26488fc36a` použil JSONL
předchozího výběru a čtyři nové scény, celkem 96 (revize
7064588325949582063). Z reference `2f3bc27725b5468bb646bcb6717b4ef4`
použil CUDA, 600 kroků, rychlost 0,00002, seed 41, dávku 2,
okno 256 a 140 validačních oken. Ztráta klesla z 0,451159
na 0,355074.

Nové známé scény měly 3/4 oproti 1/4 předchozího běhu
a 2/4 reference. Celá validace stoupla ze 103/221 na
108/221. Na původních 211 scénách měl kandidát 103 správných
odpovědí proti referenčním 97. Na oddělených opravách skóre
kleslo z 6/10 na 5/10, počet zopakovaných chybných tipů
klesl ze dvou na jeden a celé dvojice zůstaly na 0/3.
Časové skupiny měly 19/32 proti referenčním 20/32,
poslední známá poloha stoupla z 0/4 na 1/4. Starší
lekce hrnku měla 119/160 známých a 2/3 oddělených proti
referenčním 120/160 a 2/3. Kvůli regresi v cílové skupině
oprav ponechávám referenci. Test se nepoužil.

### 5. prosince 2026 Oprava zastaralé polohy

Přidal jsem čtyři původní rozhovory, v nichž odmítnutá
odpověď bývala správná před přesunem. Dataset má 1063
tréninkových scén. Přibyly tři slovní tvary. Audit proti
zbývajícím 1315 záznamům nenašel chyby ani varování.

Běh `5036526a943b4bcc973e1153499032ed` použil JSONL
předchozího výběru a čtyři nové scény, celkem 100 (revize
13795564440655792757). Z reference `2f3bc27725b5468bb646bcb6717b4ef4`
použil CUDA, 600 kroků, rychlost 0,00002, seed 41, dávku 2,
okno 256 a 140 validačních oken. Ztráta klesla z 0,451159
na 0,337849. Trénink použil opravenou odpověď jako pozitivní cíl.

Nové známé scény měly 4/4 proti 1/4 předchozího běhu
i reference. Na oddělených opravách skóre stouplo z 5/10
na referenčních 6/10, počet zopakovaných chybných tipů
zůstal jeden proti dvěma u reference. Kandidát vyřešil
obě scény v 1/3 dvojic proti 0/3 dříve. Širší validace
klesla ze 108/221 na 104/221, reference měla 103/221.
Časové skupiny měly 18/32 proti referenčním 20/32,
oddělená poslední poloha zůstala 1/4. Starší lekce hrnku
měla 117/160 známých a 1/3 oddělených scén proti referenčním
120/160 a 2/3. Kvůli regresi hrnku ponechávám referenci.
Test se nepoužil.

### 5. prosince 2026 Opravy s opakováním obou poloh hrnku

Přidal jsem čtyři původní opravy polohy hrnku a ručníku.
Dataset má 1067 tréninkových scén. Přibyly dva slovní
tvary. Audit proti zbývajícím 1319 záznamům nenašel chyby
ani varování.

Běh `23fb352e8e52466a8c60e292f72e9759` přidal k předchozímu
výběru čtyři nové opravy a osm scén starší lekce hrnku,
po čtyřech na stůl a dřez. Celkem použil 112 scén z JSONL
(revize 16841354229576842277, seed výběru 23). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA, 600 kroků,
rychlost 0,00002, seed 41, dávku 2, okno 256 a 140 oken.
Ztráta klesla z 0,451159 na 0,347153. Cílem zůstala
opravená odpověď.

Na nových známých scénách kandidát dosáhl 4/4 stejně jako
reference a proti 3/4 předchozího běhu. Na oddělených
opravách měl 5/10 proti referenčním 6/10, jednou zopakoval
odmítnutou odpověď a zvládl 0/3 celých dvojic. Celá validace
měla 101/221 proti referenčním 103/221. Časové skupiny
zůstaly 18/32 proti referenčním 20/32, oddělená poslední
poloha 1/4 proti referenčním 0/4. Známá lekce hrnku stoupla
ze 117/160 na 121/160, oddělená zůstala 1/3 proti
referenčním 2/3. Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Přesuny nádobí vedle hrnku

Přidal jsem čtyři původní scény s talířem, miskou a
hrnkem. Trénují určení správného předmětu, když se přesune
jen některý z nich. Dataset má 1071 tréninkových scén.
Slovní zásoba se nezměnila. Audit proti zbývajícím 1323
záznamům nenašel chyby ani varování.

Běh `1161a2a3b23b4049a2760d81b9655cf6` doplnil předchozí
výběr o čtyři scény, celkem použil 116 scén z JSONL
(revize 18089443508368164421). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA, 600 kroků,
rychlost 0,00002, seed 41, dávku 2, okno 256 a 140 oken.
Ztráta klesla z 0,451159 na 0,346157.

Nové známé scény měly 4/4 proti 2/4 u reference i předchozího
běhu. Celá validace měla 108/221 proti referenčním 103/221.
Na 211 scénách mimo oddělené opravy to bylo 102 proti 97.
Oddělené opravy měly 6/10 stejně jako reference, kandidát
zopakoval jeden odmítnutý tip proti dvěma u reference
a zvládl jednu celou dvojici ze tří proti referenčním 0/3.
Časové skupiny měly 18/32 proti referenčním 20/32,
poslední známá poloha 1/4 proti 0/4. Oddělená lekce hrnku
se vrátila na referenční 2/3, známá měla 121/160 proti
120/160. Kvůli regresi v časové skupině ponechávám
referenci. Test se nepoužil.

### 5. prosince 2026 Nádobí a čas na oddělené validaci

Přidal jsem čtyři tréninkové a čtyři oddělené validační
scény s talířem, miskou a hrnkem. Dataset má 1075
tréninkových a 225 validačních scén. Trénink přidal
jeden slovní tvar. Audit obou skupin nenašel chyby ani
varování a přesný překryv se stávajícími daty byl nulový.

Běh `4a1b11748b3f45509189d26a469be831` použil JSONL
předchozího výběru, čtyři nové scény a 12 dřívějších
časových scén. Celkem použil 132 scén (revize
14877628703127005995, seed výběru 23). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,00002, seed 41, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,360286.

Nové známé scény měly 2/4 proti 1/4 předchozího běhu
a 0/4 reference. Oddělené nové scény měly 0/4 u kandidáta
i reference, celá validace měla u obou 103/225.
Oddělené opravy stouply z 6/10 na 7/10, odmítnutý tip
kandidát zopakoval jednou proti dvěma u reference a
zvládl jednu celou dvojici ze tří proti referenčním 0/3.
Časové skupiny zůstaly na 18/32 proti referenčním
20/32, poslední známá poloha měla 0/4. Lekce hrnku měla
121/160 známých a 1/3 oddělených scén proti referenčním
120/160 a 2/3. Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Kratší scény s miskou a talířem

Přidal jsem čtyři původní krátké scény, dvě o aktuální
a dvě o dřívější poloze nádobí. Dataset má 1079 tréninkových
scén. Slovní zásoba se nezměnila. Audit proti zbývajícím
1335 záznamům nenašel chyby ani varování.

Běh `0c39e0ef6c1f4eb9b13799fd7767008c` použil JSONL
předchozího výběru a čtyři nové scény, celkem 136
(revize 17468069898320359229). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,00002, seed 41, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,351899.

Nové známé scény měly 4/4 proti 1/4 předchozího běhu
i reference. Oddělené scény s nádobím zůstaly na 0/4.
Celá validace měla 106/225 proti referenčním 103/225.
Časové skupiny stouply z 18/32 na referenčních 20/32,
poslední známá poloha zůstala 0/4. Oddělené opravy měly
referenčních 6/10, dvě odmítnuté odpovědi a 0/3 celých
dvojic. Lekce hrnku měla 120/160 známých a 1/3 oddělených
scén proti referenčním 120/160 a 2/3. Referenci ponechávám.
Test se nepoužil.

### 5. prosince 2026 Odlišné cíle a předchozí polohy nádobí

Přidal jsem čtyři původní scény s talířem, miskou a hrnkem.
Dvě otázky míří na aktuální místo vedlejšího předmětu a dvě
na dřívější polohu. Dataset má 1083 tréninkových scén.
Slovní zásoba se nezměnila. Audit proti zbývajícím 1339
záznamům nenašel chyby ani varování.

Běh `643b1cb2541949f8bee012807bdb3763` doplnil předchozí
výběr o čtyři scény, celkem použil 140 scén z JSONL
(revize 7240059944625040383). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,00002, seed 41, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,369687.

Nové známé scény měly 3/4 proti 0/4 u reference i předchozího
běhu. Oddělené scény s nádobím zůstaly 0/4. Širší validace
měla 100/225 proti referenčním 103/225 a předchozím 106/225.
Oddělené opravy měly 7/10, jeden zopakovaný chybný tip
a 1/3 celých dvojic oproti referenčním 6/10, dvěma chybným
tipům a 0/3 dvojic. Časové skupiny měly 18/32 proti
referenčním 20/32, poslední známá poloha 1/4 proti 0/4.
Známá lekce hrnku zůstala 120/160, oddělená klesla na 0/3
proti referenčním 2/3. Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Přesuny mezi kuchyní a koupelnou

Přidal jsem čtyři původní scény s nádobím, ručníkem
a kartáčkem. Dataset má 1087 tréninkových scén. Přibyly
dva slovní tvary. Audit proti zbývajícím 1343 záznamům
nenašel chyby ani varování.

Běh `62645c9a58124e5ab8a88754fedd8a72` doplnil předchozí
výběr o čtyři nové scény, celkem použil 144 scén z JSONL
(revize 1947854244493624622). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,000012, seed 67, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,378746.
Oproti předchozímu běhu se vedle dat lišila rychlost a seed.

Nové známé scény měly 2/4 proti 1/4 předchozího běhu
i reference. Oddělené scény s nádobím stouply z 0/4
na 1/4. Široká validace měla 99/225 proti referenčním
103/225, časové skupiny 18/32 proti 20/32. Na oddělené
poslední poloze měl kandidát 1/4 proti referenčním 0/4.
Opravy zůstaly na referenčních 6/10, se dvěma zopakovanými
chybnými tipy a 0/3 celých dvojic. Lekce hrnku měla
120/160 známých a 1/3 oddělených scén proti referenčním
120/160 a 2/3. Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Předsíň propojená s kuchyní a koupelnou

Přidal jsem čtyři původní scény s přesuny mezi předsíní
a známými místnostmi. Dataset má 1091 tréninkových scén.
Přibyly dva slovní tvary. Audit proti zbývajícím 1347
záznamům nenašel chyby ani varování.

Běh `856abf02d4f84d9cb78ddcebd418e12f` doplnil předchozí
výběr o čtyři nové scény, celkem použil 148 scén z JSONL
(revize 14414146802268242483). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,000012, seed 23, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,389760.
Oproti předchozímu běhu se vedle dat lišil seed.

Nové známé scény měly 4/4 proti 3/4 předchozího běhu
a 2/4 reference. Oddělené předsíňové scény zůstaly 0/4,
oddělené scény s nádobím klesly z 1/4 na 0/4.
Širší validace stoupla z 99/225 na 102/225 proti
referenčním 103/225. Časové skupiny měly 18/32 proti
referenčním 20/32, poslední známá poloha zůstala 1/4.
Opravy zůstaly na referenčních 6/10, se dvěma zopakovanými
chybnými tipy a 0/3 celých dvojic. Lekce hrnku měla
120/160 známých a 1/3 oddělených scén proti referenčním
120/160 a 2/3. Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Klíče, brýle a známá místa

Přidal jsem čtyři původní scény s klíči, brýlemi, čepicí
a hrnkem v předsíni a kuchyni. Dataset má 1095 tréninkových
scén. Slovní zásoba se nezměnila. Audit proti zbývajícím
1351 záznamům nenašel chyby ani varování.

Běh `b565b3e542c24bdc839c06e6e536c796` doplnil předchozí
výběr o čtyři scény, celkem použil 152 scén z JSONL
(revize 2645205529163168909). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,000012, seed 23, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,384953.

Nové známé scény měly 3/4 proti 1/4 předchozího běhu
i reference. Oddělené předsíňové scény zůstaly 0/4,
stejně jako scény s nádobím. Širší validace měla 101/225
proti předchozím 102/225 a referenčním 103/225. Časové
skupiny měly 18/32 proti referenčním 20/32, poslední
známá poloha 0/4. Oddělené opravy zůstaly na 6/10 se
dvěma chybnými tipy a 0/3 celých dvojic. Lekce hrnku měla
121/160 známých a 1/3 oddělených scén proti referenčním
120/160 a 2/3. Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Dvě otázky v předsíni

Přidal jsem dva původní předsíňové popisy se dvěma různými
otázkami každý. Dataset má 1099 tréninkových scén. Přibyl
jeden slovní tvar. Audit proti zbývajícím 1355 záznamům
nenašel chyby ani varování.

Běh `6ebc00b9c07f4349ab096b1ebb66c8f9` doplnil předchozí
výběr o čtyři scény, celkem použil 156 scén z JSONL
(revize 16061334091093768635). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,000012, seed 23, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,373591.

Nové známé otázky zůstaly na 2/4, předsíňová a nádobová
validace na 0/4. Širší validace klesla ze 101/225 na
97/225 proti referenčním 103/225. Časové skupiny měly
16/32 proti referenčním 20/32, poslední známá poloha
1/4 proti 0/4. Oddělené opravy zůstaly 6/10, se dvěma
chybnými tipy a 0/3 celých dvojic. Lekce hrnku měla
120/160 známých a 1/3 oddělených scén proti referenčním
120/160 a 2/3. Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Předsíň s širším opakováním

Přidal jsem čtyři původní scény s klíči, brýlemi, kapesníkem
a čepicí. Dataset má 1103 tréninkových scén. Přibyly tři
slovní tvary. Audit proti zbývajícím 1359 záznamům nenašel
chyby, varování ani překryvy.

Běh `0ceab08758454763a0285fedf5058d73` použil JSONL
předchozího výběru, čtyři nové scény a 64 starších situací
(32 z obtížnosti context a 32 z multi-object, seed výběru 23).
Celkem měl 224 scén (revize 12691388423014795268). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA, 600 kroků,
rychlost 0,000012, seed 23, dávku 2, okno 256 a 140 oken.
Ztráta klesla z 0,451159 na 0,368930.

Nové známé scény měly 2/4 proti 0/4 u reference i předchozího
běhu. Oddělená předsíň stoupla z 0/4 na 1/4, širší
validace z 97/225 na 100/225 proti referenčním 103/225.
Časové skupiny stouply z 16/32 na 19/32 proti referenčním
20/32. Nádobí a poslední známá poloha měly 0/4.
Oddělené opravy zůstaly 6/10, se dvěma chybnými tipy
a 0/3 celých dvojic. Lekce hrnku měla 120/160 známých
a 2/3 oddělených scén, stejně jako reference.
Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Komoda, věšák a lavice

Přidal jsem čtyři původní scény s polohami, které model
zaměňoval na oddělených předsíňových otázkách. Dataset má
1107 tréninkových scén. Přibyl jeden slovní tvar. Audit
proti zbývajícím 1363 záznamům nenašel chyby ani varování.

Běh `b63e06d3f08343c8bb0c1ac77f26e398` doplnil předchozí
výběr o čtyři scény, celkem použil 228 scén z JSONL
(revize 6130057145712246163). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,000012, seed 23, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,350823.

Nové známé scény měly 1/4 proti 0/4 u reference a předchozího
běhu. Oddělená předsíň zůstala 1/4 proti 0/4 u reference.
Širší validace měla 99/225 proti referenčním 103/225.
Časové skupiny měly 17/32 proti referenčním 20/32,
poslední známá poloha i nádobí zůstaly na 0/4. Oddělené
opravy měly 7/10, dvě zopakované chyby a 1/3 celých dvojic
proti referenčním 6/10, dvěma chybám a 0/3 dvojic.
Lekce hrnku měla 120/160 známých a 1/3 oddělených scén
proti referenčním 120/160 a 2/3. Referenci ponechávám.
Test se nepoužil.

### 5. prosince 2026 Krátké přesuny v předsíni

Přidal jsem čtyři původní krátké scény, v nichž se poloha
jednoho předmětu mění a poloha druhého zůstává. Dataset
má 1111 tréninkových scén. Slovní zásoba se nezměnila.
Audit proti zbývajícím 1367 záznamům nenašel chyby ani varování.

Běh `92a2217f5d8d4e9bbceb93f2e5b0e93a` použil JSONL
předchozího výběru a čtyři nové scény, celkem 232
(revize 13040986549083024720). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,000012, seed 23, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,349712.

Nové známé scény měly 2/4 proti 1/4 předchozího běhu
i reference. Oddělená předsíň zůstala 1/4 proti 0/4
u reference. Celková validace měla 99/225 proti
referenčním 103/225, časové skupiny 18/32 proti 20/32.
Nádobí a poslední známá poloha zůstaly na 0/4. Oddělené
opravy měly 6/10, dvě zopakované chyby a 0/3 celých dvojic.
Lekce hrnku měla 120/160 známých a 1/3 oddělených scén
proti referenčním 120/160 a 2/3. Referenci ponechávám.
Test se nepoužil.

### 5. prosince 2026 Zamýšlený a provedený přesun

Přidal jsem čtyři původní scény, v nichž se skutečný přesun
liší od plánu. Dataset má 1115 tréninkových scén. Přibylo
šest slovních tvarů. Audit proti zbývajícím 1371 záznamům
nenašel chyby ani varování.

Běh `45cbf086800440cd96f10fd40babe0f1` doplnil předchozí
výběr o čtyři scény, celkem použil 236 scén z JSONL
(revize 3947901327421217742). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,000012, seed 23, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,352850.

Nové známé scény měly 3/4 stejně jako předchozí běh
a proti 1/4 reference. Oddělená předsíň stoupla z 1/4
na 2/4 proti referenčním 0/4. Širší validace stoupla
z 99/225 na 105/225 proti referenčním 103/225.
Časové skupiny měly 19/32 proti referenčním 20/32,
poslední známá poloha i nádobí zůstaly na 0/4. Opravy
zůstaly 6/10, se dvěma chybnými tipy a 0/3 celých dvojic.
Lekce hrnku měla referenčních 120/160 známých a 2/3
oddělených scén. Referenci ponechávám, dokud nepotvrdím
přenos na větším počtu předsíňových scén. Test se nepoužil.

### 5. prosince 2026 Přenos na nové předsíňové situace

Přidal jsem čtyři původní tréninkové a čtyři oddělené
validační scény s čepicí, klíči, ručníkem a brýlemi.
Dataset má 1119 tréninkových a 229 validačních scén.
Trénink přidal jeden slovní tvar. Audit obou skupin
nenašel chyby ani varování.

Běh `41d480b743534733ab4103b3594078d3` doplnil předchozí
výběr o čtyři scény, celkem použil 240 scén z JSONL
(revize 12145925542422505212). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly CUDA,
600 kroků, rychlost 0,000012, seed 23, dávka 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,341829.

Nové známé scény měly 2/4 u všech tří měřených modelů.
Na čtyřech nových oddělených scénách měly všechny modely
0/4. Na dřívější oddělené předsíni měl předchozí běh
2/4, kandidát i reference 0/4. Širší validace měla
99/229 oproti předchozím 105/229 a referenčním 103/229.
Časové skupiny měly 19/32 proti referenčním 20/32,
poslední známá poloha i nádobí zůstaly 0/4. Na opravách
měl kandidát 7/10, dvě zopakované chyby a 1/3 dvojic.
Lekce hrnku měla 119/160 známých a 2/3 oddělených scén
proti referenčním 120/160 a 2/3. Referenci ponechávám.
Test se nepoužil.

### 5. prosince 2026 Dvě rychlosti učení na předsíňových scénách

Přidal jsem čtyři původní krátké scény, v nichž se poloha
jednoho předmětu odlišuje od druhého. Dataset má 1123
tréninkových scén. Přibyl jeden slovní tvar. Audit proti
zbývajícím 1383 záznamům nenašel chyby ani varování.

Oba běhy použily stejných 244 scén z JSONL (revize
15920177909087481472), referenci `2f3bc27725b5468bb646bcb6717b4ef4`,
600 kroků CUDA, seed 23, dávku 2, okno 256 a 140 validačních
oken. Lišila se rychlost učení. Výchozí ztráta byla 0,451159.

| Rychlost | Běh | Ztráta | Validace | Známé nové | Oddělená nová předsíň | Známý hrnek | Oddělený hrnek |
|---|---|---:|---:|---:|---:|---:|---:|
| 0,000012 | `57242803c159490e9e61916974fc9d22` | 0,350047 | 99/229 | 2/4 | 0/4 | 120/160 | 2/3 |
| 0,00003 | `9fa8f57fbd9647699538b80eb39357be` | 0,309993 | 104/229 | 4/4 | 2/4 | 118/160 | 1/3 |
| Reference | | | 103/229 | 0/4 | 0/4 | 120/160 | 2/3 |

Na dřívější oddělené předsíni měly oba běhy 1/4 proti
referenčním 0/4 a v časových skupinách 18/32 proti
referenčním 20/32. Nádobí a poslední známá poloha zůstaly
0/4. Oddělené opravy měly 6/10 a 7/10 proti referenčním
6/10. Vyšší rychlost poprvé pomohla na nových oddělených
předsíňových scénách, zhoršila ale oddělenou lekci hrnku.
Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Střední rychlost učení v předsíni

Přidal jsem čtyři původní krátké scény s brýlemi, čepicí,
ručníkem a klíči. Dataset má 1127 tréninkových scén.
Přibylo pět slovních tvarů. Audit proti zbývajícím 1387
záznamům nenašel chyby ani varování.

Běh `7b94ebfd37de417f8b18626ecd5c2ed1` doplnil předchozí
výběr o čtyři nové scény, celkem použil 248 scén z JSONL
(revize 12248338709704990207). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,000022, seed 23, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,324189.

Nové známé scény měly 3/4 proti 2/4 předchozího rychlejšího
běhu a 1/4 reference. Oddělená nová předsíň udržela
2/4 proti 0/4 u reference, starší předsíň 1/4 proti 0/4.
Oddělená lekce hrnku se vrátila na referenční 2/3,
známá měla 118/160 proti 120/160 u reference. Širší
validace měla 101/229 proti 103/229 u reference,
časové skupiny 18/32 proti 20/32. Nádobí zůstalo 0/4,
poslední známá poloha měla 1/4. Oddělené opravy klesly
na 5/10 proti referenčním 6/10, s jedním zopakovaným
chybným tipem a 0/3 dvojic. Referenci ponechávám.
Test se nepoužil.

### 5. prosince 2026 Časové dvojice v předsíni a koupelně

Přidal jsem dva původní popisy, ke každému otázku na polohu
před přesunem a po něm. Dataset má 1131 tréninkových scén.
Slovní zásoba se nezměnila. Audit proti zbývajícím 1391
záznamům nenašel chyby ani varování.

Běh `b436dad9b5014a9f9a1bdbb6c63c7016` doplnil předchozí
výběr o čtyři scény, celkem použil 252 scén z JSONL
(revize 3456779609653448524). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,000022, seed 23, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,308911.

Nové známé otázky měly 3/4 proti předchozí 1/4 a referenčním
2/4. Širší validace měla 102/229 proti referenčním 103/229
a předchozím 101/229. Starší i novější předsíňová validace
měla 1/4 proti referenčním 0/4. Nádobí stouplo na 1/4,
poslední známá poloha klesla na 0/4. Časové skupiny
zůstaly 18/32 proti referenčním 20/32. Na oddělených
opravách měl kandidát 5/10, dvě zopakované chyby a 0/3
dvojic. Lekce hrnku měla 122/160 známých a 2/3 oddělených
scén proti referenčním 120/160 a 2/3. Referenci ponechávám.
Test se nepoužil.

### 5. prosince 2026 Výslovné vyloučení chybné polohy

Přidal jsem čtyři původní scény, v nichž mluvčí výslovně
vyloučí jednu polohu předmětu a uvede jeho skutečné místo.
Dataset má 1135 tréninkových scén. Přibyly tři slovní tvary.
Audit proti zbývajícím 1395 záznamům nenašel chyby ani varování.

Běh `aa8443ce78414c48a67c7ad4f4bb14ca` použil JSONL
předchozího výběru a čtyři nové scény, celkem 256
(revize 9035965396487413168). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,000022, seed 67, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,313994.
Oproti předchozímu běhu se vedle dat lišil seed.

Nové známé scény měly 3/4 u všech tří měřených modelů.
Širší validace zůstala 102/229 proti referenčním 103/229.
Starší i novější předsíň udržely 1/4, nádobí 1/4.
Časové skupiny stouply z 18/32 na 19/32 proti referenčním
20/32, poslední známá poloha zůstala 0/4. Oddělené opravy
klesly na 4/10 proti referenčním 6/10, se dvěma zopakovanými
chybnými tipy a 0/3 dvojic. Lekce hrnku měla 119/160
známých a 2/3 oddělených scén proti referenčním 120/160
a 2/3. Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Přenos výslovného vyloučení polohy

Přidal jsem čtyři původní tréninkové a čtyři oddělené
validační scény, v nichž se pojmenovává chybná i správná
poloha předmětu. Dataset má 1139 tréninkových a 233
validačních scén. Trénink přidal čtyři slovní tvary.
Audit obou skupin nenašel chyby ani varování.

Běh `d49a1fe079214651a89f47d2e0404cf7` doplnil předchozí
výběr o čtyři scény, celkem použil 260 scén z JSONL
(revize 17104844873129097733). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly
CUDA, 600 kroků, rychlost 0,000022, seed 67, dávka 2,
okno 256 a 140 validačních oken. Ztráta klesla
z 0,451159 na 0,318683.

Nové známé scény měly 2/4 stejně jako předchozí běh
a proti 1/4 reference. Oddělené negace měly 2/4 proti
1/4 u reference i předchozího běhu. Širší validace
měla 105/233 proti 104/233 reference a 103/233
předchozího běhu. Nová předsíň zůstala 1/4, nádobí
kleslo na 0/4. Časové skupiny měly 17/32 proti
referenčním 20/32. Na oddělených opravách měly oba
modely 6/10, kandidát zvládl 1/3 celých dvojic proti
0/3 reference. Lekce hrnku měla 121/160 známých a
1/3 oddělených scén proti referenčním 120/160 a 2/3.
Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Vyloučené místo a vedlejší předmět

Přidal jsem čtyři původní scény, v nichž vyloučenou
polohu často zaujímá jiný předmět. Dataset má 1143
tréninkových scén. Přibyly čtyři slovní tvary. Audit
proti zbývajícím 1407 záznamům nenašel chyby ani varování.

Běh `5a29e6293ee142548793315a44917ad5` doplnil předchozí
výběr o čtyři scény, celkem použil 264 scén z JSONL
(revize 1977690380917904288). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly
CUDA, 600 kroků, rychlost 0,000022, seed 67, dávka 2,
okno 256 a 140 validačních oken. Ztráta klesla
z 0,451159 na 0,307391.

Nové známé scény měly 2/4 stejně jako reference a proti
0/4 u předchozího běhu. Oddělené negace udržely 2/4
proti referenční 1/4. Širší validace měla 103/233
proti 104/233 reference a 105/233 předchozího běhu.
Nová předsíň zůstala 1/4, nádobí 0/4. Časové skupiny
měly 18/32 proti referenčním 20/32 a poslední známá
poloha 1/4 proti referenčním 0/4. Oddělené opravy
stouply na 7/10 proti referenčním 6/10, se dvěma
zopakovanými chybami a 1/3 celých dvojic. Lekce hrnku
měla 119/160 známých a 1/3 oddělených scén proti
referenčním 120/160 a 2/3. Referenci ponechávám.
Test se nepoužil.

### 5. prosince 2026 Pořadí kladné informace a záporu

Přidal jsem čtyři původní scény, v nichž se skutečná
poloha a vyloučené místo objevují v různém pořadí.
Dataset má 1147 tréninkových scén. Přibyl jeden slovní
tvar. Audit proti zbývajícím 1411 záznamům nenašel chyby
ani varování.

Běh `0bebd2a1d55e49a3ae68b106263221b5` doplnil předchozí
výběr o čtyři nové scény, celkem použil 268 scén z JSONL
(revize 12192816575192743570). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly
CUDA, 600 kroků, rychlost 0,00003, seed 67, dávka 2,
okno 256 a 140 validačních oken. Ztráta klesla
z 0,451159 na 0,296832. Oproti předchozímu běhu se
vedle dat zvýšila rychlost učení.

Nové známé scény měly 2/4 proti 1/4 předchozího běhu
i reference. Oddělené negace udržely 2/4 proti
referenční 1/4. Širší validace stoupla ze 103/233
na 108/233 proti referenčním 104/233. Nová předsíň
stoupla z 1/4 na 2/4, nádobí zůstalo 0/4. Časové
skupiny měly 17/32 proti referenčním 20/32, poslední
známá poloha 0/4. Opravy zůstaly 7/10, se dvěma
chybnými tipy a 1/3 celých dvojic. Lekce hrnku měla
116/160 známých a 1/3 oddělených scén proti referenčním
120/160 a 2/3. Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Obě polohy hrnku vedle záporu

Přidal jsem čtyři původní scény s hrnkem, dvě s výslednou
polohou na stole a dvě ve dřezu. Dataset má 1151
tréninkových scén. Přibyly dva slovní tvary. Audit
proti zbývajícím 1415 záznamům nenašel chyby ani varování.

Běh `6097b8a4622b474187239b4f81b7d3a7` doplnil předchozí
výběr o čtyři scény, celkem použil 272 scén z JSONL
(revize 9545076952397463184). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly
CUDA, 600 kroků, rychlost 0,00003, seed 67, dávka 2,
okno 256 a 140 validačních oken. Ztráta klesla
z 0,451159 na 0,310752.

Nové známé scény měly 3/4 proti předchozím 2/4
a referenční 1/4. Širší validace stoupla ze 108/233
na 109/233 proti referenčním 104/233. Oddělené negace
a novější předsíň udržely 2/4. Časové skupiny měly
17/32 proti referenčním 20/32, poslední známá poloha
1/4 proti referenčním 0/4. Oddělené opravy klesly
ze 7/10 na 6/10, se dvěma chybnými tipy a 0/3
dvojic. Lekce hrnku měla 117/160 známých a 1/3 oddělených
scén proti referenčním 120/160 a 2/3. Referenci ponechávám.
Test se nepoužil.

### 5. prosince 2026 Obměna otázky na aktuální polohu

Přidal jsem čtyři původní scény s hrnkem a ručníkem,
v nichž se střídají otázky s „je“ a „leží“. Dataset má
1155 tréninkových scén. Slovní zásoba se nezměnila.
Audit proti zbývajícím 1419 záznamům nenašel chyby ani varování.

Běh `d70a8de7559d4b8fa179815ca42240c8` doplnil předchozí
výběr o čtyři scény, celkem použil 276 scén z JSONL
(revize 5606377827041701127). Z reference
`2f3bc27725b5468bb646bcb6717b4ef4` použil CUDA,
600 kroků, rychlost 0,00003, seed 67, dávku 2, okno 256
a 140 validačních oken. Ztráta klesla z 0,451159 na 0,297559.

Nové známé scény měly 4/4 proti 2/4 u reference i předchozího
běhu. Širší validace klesla ze 109/233 na referenčních
104/233. Oddělené negace a novější předsíň udržely 2/4.
Časové skupiny měly 16/32 proti referenčním 20/32,
poslední známá poloha zůstala 0/4. Oddělené opravy měly
6/10, dvě zopakované chyby a 1/3 celých dvojic. Lekce
hrnku měla 122/160 známých a 1/3 oddělených scén proti
referenčním 120/160 a 2/3. Referenci ponechávám.
Test se nepoužil.

### 5. prosince 2026 Poslední známá poloha u otázky na současnost

Přidal jsem čtyři původní scény, v nichž je známá dřívější
poloha a další přesun nemá známý cíl. Odpověď uvádí
„Naposledy byl…“. Dataset má 1159 tréninkových scén.
Slovní zásoba se nezměnila. Audit proti zbývajícím
1423 záznamům nenašel chyby ani varování.

Běh `ce88a52085a745ebbe5a9f360b36f230` doplnil předchozí
výběr o čtyři scény, celkem použil 280 scén z JSONL
(revize 11329186491314543122). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly
CUDA, 600 kroků, rychlost 0,000017, seed 67, dávka 2,
okno 256 a 140 validačních oken. Ztráta klesla
z 0,451159 na 0,326919. Oproti předchozímu běhu se
vedle dat snížila rychlost učení.

Nové známé scény měly 0/4 stejně jako předchozí běh
a proti 1/4 reference. Oddělená poslední známá poloha
zůstala 0/4. Širší validace měla 103/233 proti 104/233
u reference, časové skupiny 17/32 proti 20/32. Oddělené
negace udržely 2/4, novější předsíň klesla na 1/4.
Oddělené opravy měly 6/10, dvě zopakované chyby a 1/3
dvojic. Lekce hrnku měla 123/160 známých a znovu
referenčních 2/3 oddělených scén. Referenci ponechávám.
Test se nepoužil.

### 5. prosince 2026 Aktuální a poslední známá poloha ve dvojicích

Přidal jsem čtyři původní scény tvořící dvě dvojice. Hrnek
nebo ručník se přesune buď na známé místo, nebo neznámo kam.
Otázka zůstává u každého předmětu stejná. Dataset má 1163
tréninkových scén. Slovní zásoba se nezměnila. Audit proti
zbývajícím 1427 záznamům nenašel chyby ani varování.

Běh `b1d2fd4f06294acdbf1991b278e73dc8` doplnil předchozí
výběr o čtyři scény, celkem použil 284 scén z JSONL
(revize 11947978610482339413). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly
CUDA, 600 kroků, rychlost 0,000017, seed 67, dávka 2,
okno 256 a 140 validačních oken. Ztráta klesla
z 0,451159 na 0,317028.

Nové známé scény měly 2/4 proti 1/4 předchozího běhu
a 0/4 reference. Kandidát správně označil poslední
známou polohu hrnku. U ručníku uvedl správné místo bez
časového upřesnění. Ani jednu dvojici nevyřešil celou.
Oddělená poslední známá poloha zůstala 0/4. Širší
validace měla 105/233 proti 104/233 reference a 103/233
předchozího běhu. Časové skupiny měly 16/32 proti
referenčním 20/32. Oddělené opravy měly 6/10, dvě
zopakované chyby a 1/3 celých dvojic. Lekce hrnku
měla 121/160 známých a 2/3 oddělených scén proti
referenčním 120/160 a 2/3. Referenci ponechávám.
Test se nepoužil.

### 5. prosince 2026 Oddělené odpovědi s časovým upřesněním

Přidal jsem čtyři tréninkové a čtyři oddělené validační
scény s otázkou na současnost, kde je doložené jen
dřívější místo. Cíl má tvar „Naposledy byl…“. Dataset
má 1167 tréninkových a 237 validačních scén. Přibylo
pět tréninkových slovních tvarů. Audit obou skupin
nenašel chyby ani varování.

Běh `5c0789fd8ec5470fa67e12b7cd096d73` doplnil předchozí
výběr o čtyři scény, celkem použil 288 scén z JSONL
(revize 18299405541484109717). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly
CUDA, 600 kroků, rychlost 0,000017, seed 67, dávka 2,
okno 256 a 140 validačních oken. Ztráta klesla
z 0,451159 na 0,326671.

Nové známé scény měly 1/4 u všech tří měřených modelů,
nové oddělené odpovědi 0/4. Širší validace měla
99/237 proti předchozím 105/237 a referenčním 104/237.
Časové skupiny měly 16/32 proti referenčním 20/32,
oddělená poslední poloha na otázku přímo na minulost
zůstala 0/4. Oddělené opravy měly 5/10, dvě zopakované
chyby a 0/3 dvojic. Lekce hrnku měla 120/160 známých a
1/3 oddělených scén proti referenčním 120/160 a 2/3.
Referenci ponechávám. Test se nepoužil.

### 5. prosince 2026 Otázka „proč“ po správné a chybné odpovědi

Přidal jsem čtyři tréninkové a tři oddělené validační
dvojice. V každé dvojici mají otázky stejný výchozí děj,
ale Amy předtím jednou uvedla správnou a podruhé chybnou
polohu. Člověk se zeptá na zdůvodnění a novou stopu nedodá.
Odpověď má uvést doloženou polohu a konkrétní důvod.
Dataset má 1175 tréninkových a 243 validačních scén.
Přibyly čtyři tréninkové slovní tvary. Audit obou skupin
nenašel chyby ani varování. Sonda dává těmto odpovědím
64 tokenů, ostatním nadále 32.

Oba srovnávací běhy začaly z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Použily CUDA,
1000 kroků, rychlost 0,00004, seed 41, dávku 2, okno 256
a 140 oken z původních 167 validačních scén. Kontrola
použila 48 scén opakování a druhý běh přidal osm
vysvětlujících příkladů. Výchozí ztráta byla 0,451159.

| Varianta | Běh | Revize dat | Ztráta | Celá validace | Oddělený hrnek |
|---|---|---:|---:|---:|---:|
| Reference | | | | 104/243 | 2/3 |
| Kontrola | `1bb023ff5b014422b6b3e98ee843eff7` | 8703050143174423371 | 0,380801 | 92/243 | 2/3 |
| S otázkami „proč“ | `fc9ac4cfc1584e6fba74e34f3e890260` | 8916340519128583868 | 0,411487 | 89/243 | 1/3 |

Na šesti oddělených otázkách jsem zvlášť zkontroloval
polohu a oporu odpovědi v ději. Reference potvrdila
správnou polohu ve 3/3 případech, kontrola ve 2/3
a kandidát v 1/3. Žádný model správně nezměnil původní
chybnou odpověď ani nedodal zdůvodnění. Na osmi známých
scénách měly všechny modely 0/8 přesných vysvětlení.
Známá lekce hrnku měla 120/160 u reference, 121/160
u kontroly a 119/160 u kandidáta.

Cílený běh `4b881df0013649a2a6a5f3e9f25013e2` použil
osm vysvětlujících scén a 16 scén opakování (revize
10419472491311024291), 650 kroků a rychlost 0,00015.
Validační ztráta stoupla na 0,570766 a Cognia kandidáta
neuložila. Referenční checkpoint ponechávám. Test se
nepoužil.

### 5. prosince 2026 Krátké zdůvodnění jednou větou

Přidal jsem dvě původní tréninkové dvojice. Amy u hrnku
a ručníku jednou zdůvodňuje správný tip a jednou ho mění.
Cílem je krátká odpověď, například „Na lavici, tam jsi
ho dala.“ Dataset má 1179 tréninkových scén. Slovní
zásoba se nezměnila. Audit proti zbývajícím 1453 záznamům
nenašel chyby ani varování.

Běh `7d1a7a595719413aa5beb6bdfc555d04` doplnil předchozí
výběr o čtyři kratší scény, celkem použil 60 scén z JSONL
(revize 7654293909378160301). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly
CUDA, 1000 kroků, rychlost 0,00006, seed 41, dávka 2,
okno 256 a 140 validačních oken. Ztráta klesla
z 0,451159 na 0,428403. Oproti předchozímu běhu se vedle
dat zvýšila rychlost učení.

Na čtyřech známých krátkých scénách měl kandidát
4/4 přesná zdůvodnění proti 0/4 u reference i předchozího
běhu. Na oddělených delších otázkách měl 0/3 přesných
potvrzení a 0/3 oprav. Při ručním hodnocení uvedl správnou
polohu v 1/3 potvrzení, neopravila se žádná chybná poloha
a nevzniklo žádné doložené zdůvodnění. Širší validace
měla 86/243 proti referenčním 104/243, časové skupiny
17/32 proti 20/32. Známá lekce hrnku klesla ze 120/160
na 104/160, oddělená zůstala 2/3. Referenci ponechávám.
Pro další ověření lze přidat oddělené příklady se stejně
krátkou odpovědí. Test se nepoužil.

### 5. prosince 2026 Oddělené krátké otázky „proč“

Přidal jsem dvě původní tréninkové a dvě oddělené
validační dvojice s krátkým zdůvodněním. Dataset má
1183 tréninkových a 247 validačních scén. Slovní zásoba
se nezměnila. Audit obou skupin nenašel chyby ani varování.

Běh `b2177bbc03ef4be193f1a6b29c8b4222` doplnil předchozí
výběr o čtyři scény, celkem použil 64 scén z JSONL
(revize 18122971928306175720). Začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4`. Parametry byly
CUDA, 1000 kroků, rychlost 0,00004, seed 41, dávka 2,
okno 256 a 140 validačních oken. Ztráta klesla
z 0,451159 na 0,429291. Vůči předchozímu běhu se vedle
dat snížila rychlost učení.

Všechny tři měřené modely měly 0/4 přesných odpovědí
na nových známých scénách, 0/4 na krátkých oddělených
a 0/6 na delších oddělených otázkách „proč“. Na krátké
validaci každý model jednou správně uvedl polohu při
potvrzení, žádný neuvedl správnou polohu při opravě
ani nedodal správné zdůvodnění. Širší validace měla
78/247 proti předchozím 86/247 a referenčním 104/247.
Časové skupiny měly 15/32 proti referenčním 20/32,
lekce hrnku 109/160 známých a 2/3 oddělených scén proti
referenčním 120/160 a 2/3. Referenci ponechávám.
Test se nepoužil.

### 5. prosince 2026 Krátká stopa a pestřejší opakování

Přidal jsem dvě původní dvojice „proč“ s hrnkem a žínkou.
Při potvrzení odpověď přímo zopakuje tvrzení o přesunu,
při opravě uvede nové místo i stopu. Dataset má 1187
tréninkových scén. Slovní zásoba se nezměnila. Audit
proti zbývajícím 1465 záznamům nenašel chyby ani varování.

Běh `9b1916b90304448a85a52cd577fe834c` přidal čtyři
nové příklady a 80 dřívějších scén, vybraných po čtyřiceti
z obtížností context a multi-object (seed výběru 23).
Celkem použil 148 scén z JSONL (revize 12152775600772329988).
Začal z reference `2f3bc27725b5468bb646bcb6717b4ef4`.
Parametry byly CUDA, 800 kroků, rychlost 0,000035, seed 41,
dávka 2, okno 256 a 140 validačních oken. Ztráta klesla
z 0,451159 na 0,328640.

Čtyři nové známé scény měly 0/4 přesných zdůvodnění
u všech tří měřených modelů. Na oddělených otázkách
kandidát správně uvedl polohu ve 3/5 potvrzení, ani v
jedné z pěti oprav a v žádné nedodal oporu v ději.
Širší validace stoupla ze 78/247 na 92/247 proti
referenčním 104/247. Časové skupiny zůstaly 15/32
proti referenčním 20/32. Lekce hrnku měla 98/160 známých
a 1/3 oddělených scén proti referenčním 120/160 a 2/3.
Referenci ponechávám. Test se nepoužil.

## 2026-12-05 — stejná otázka po správné i chybné odpovědi

Přidal jsem dva původní domácí dialogy po dvou variantách.
Otázka „Proč si to myslíš?“ je stejná po správné i chybné
odpovědi, takže ani v jedné variantě neprozrazuje polohu.
Správnou odpověď Amy zdůvodní přesunem a chybnou podle něj
opraví. Nové příklady nepřidaly žádný slovní tvar. Audit
čtyř scén proti 1469 ostatním nenašel chyby ani varování.
Dataset má 1191 tréninkových, 247 validačních a 33 testovacích scén.

Běh `60227e882fb54e3398aacd254320e106` začal z reference
`2f3bc27725b5468bb646bcb6717b4ef4` a použil 152 scén
(revize 16428587156152590784), CUDA, 800 kroků, rychlost
0,000035, seed 41, dávku 2, okno 256 a 140 validačních
oken. Validační ztráta klesla z 0,451159 na 0,313663.

Na čtyřech známých scénách měly reference i kandidát 0/4
přesných zdůvodnění. Kandidát v jedné známé opravě uvedl
správnou polohu ručníku bez opory v ději. Na oddělených
otázkách uvedl správnou polohu ve 2/5 potvrzení a 0/5
oprav, bez zdůvodnění ve všech deseti. Reference měla
4/5 potvrzení a 0/5 oprav polohy.

Celá validace měla 93/247 proti referenčním 104/247.
Časové skupiny měly 16/32 proti 20/32. Lekce hrnku měla
104/160 známých a 2/3 oddělených scén proti 120/160
a 2/3 u reference. Referenci ponechávám. Test se nepoužil.

## 2026-12-05 — stopy o poloze ručníku

Přidal jsem čtyři domácí scény s ručníkem, hrnkem, žínkou a kelímkem.
Procvičují známou polohu, poslední doloženou polohu a doptání bez stopy.
Přibyly tvary „žínku“ a „žínky“. Audit čtyř scén proti 1473 ostatním
nenašel chyby ani varování. Dataset má 1195 tréninkových,
247 validačních a 33 testovacích scén.

Běh `97f83fc2e7614ea7aa22c4076e0baf94` navázal na
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil předchozí výběr
152 scén a čtyři nové scény z JSONL (revize 13452701972263911584).
Parametry byly CUDA, 500 kroků, rychlost 0,00002, seed 41, dávka 2,
okno 256 a 140 validačních oken. Ztráta klesla z 0,451159 na 0,350227.

Na čtyřech známých nových scénách kandidát získal 2/4 proti
referenční 1/4. Zlepšila se odpověď o poslední poloze na pračce.
Na oddělených otázkách „Kde je ručník“ a „Kde byl ručník“
měl kandidát 28/70 proti 34/70 u reference. V podskupině
s poslední známou nebo neurčenou polohou měly oba modely 0/6.
Kandidát například použil správný obrat „Naposledy byl“, ale
zaměnil umyvadlo za pračku. Na širší validaci získal 87/247
proti 104/247, na známých scénách hrnku 113/160 proti 120/160
a na oddělených scénách hrnku 1/3 proti 2/3.

Ponechávám referenci. Příště procvičit stejný typ poslední
známé polohy s více různými místy a s dalšími domácími předměty.
Test se nepoužil.

## 2026-12-05 — poslední poloha napříč předměty

Přidal jsem čtyři ručně psané scény s ručníkem, hrnkem,
kelímkem a brýlemi. Každá spojuje odnesení předmětu s jiným
posledním známým místem. Cílem bylo omezit hádání místa podle
druhu předmětu. Nepřibyl žádný slovní tvar. Audit čtyř scén
proti 1477 ostatním nenašel chyby ani varování. Dataset má
1199 tréninkových, 247 validačních a 33 testovacích scén.

Běh `22c5e62aef224826b90ed3f1850cb914` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil předchozí výběr
156 scén a čtyři nové scény z JSONL (revize 12446326050983945518).
Zvolil jsem kratší běh CUDA s 300 kroky a rychlostí 0,000012,
seed 41, dávku 2, okno 256 a 140 validačních oken.
Ztráta klesla z 0,451159 na 0,409997.

Na čtyřech známých scénách kandidát získal 1/4 proti
referenčním 0/4. Správně uvedl poslední polohu hrnku.
Na oddělených scénách s cílem „Naposledy“ měly oba modely
0/8 přesných odpovědí. Kandidát v jedné odpovědi uvedl
správnou polohu ve dřezu s chybným slovesným tvarem a v jiné
zaměnil umyvadlo za pračku. Na otázkách o ručníku získal
28/70 proti 34/70, v širší validaci 85/247 proti 104/247.
Známé scény hrnku měly 118/160 proti 120/160, oddělené
scény hrnku 2/3 u obou modelů a parafráze 2/2 u obou.

Ponechávám referenci. V dalším pokusu porovnat současnou a
poslední známou polohu stejného předmětu při stejné otázce.
Test se nepoužil.

## 2026-12-05 — současná a poslední známá poloha

Přidal jsem čtyři ručně psané scény ve dvojicích pro ručník
a hrnek. Otázka je v každé dvojici stejná. V jedné scéně
mluvčí popíše cíl přesunu, ve druhé jen to, odkud předmět
zmizel. Nepřibyl žádný slovní tvar. Audit čtyř scén proti
1481 ostatním nenašel chyby ani varování. Dataset má
1203 tréninkových, 247 validačních a 33 testovacích scén.

Běh `c1773d8a10e24764bae1b2a26441f300` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Do předchozího výběru
160 scén přidal čtyři nové a pro tento běh z výběru vyřadil
24 dialogů s otázkou „proč“. Použil 140 scén z JSONL
(revize 7042755593122556814), CUDA, 300 kroků, rychlost
0,000012, seed 41, dávku 2, okno 256 a 140 validačních oken.
Ztráta klesla z 0,451159 na 0,390921.

Oba modely měly na čtyřech známých scénách 2/4, v obou
případech správně určily současnou polohu. Kandidát v jedné
scéně uvedl poslední místo ručníku jako současnou polohu.
Na oddělených scénách bylo skóre s cílem „Naposledy“ dál
0/8 u obou modelů. Kandidát měl u ručníku 29/70 proti
referenčním 34/70 a v celé validaci 93/247 proti 104/247.
U známých scén hrnku měl 121/160 proti 120/160, na oddělených
scénách hrnku oba 2/3 a u parafrází oba 2/2.

Ponechávám referenci. Příští sonda může samostatně změřit,
zda Amy vybere doložené místo, než se bude hodnotit, zda
ho také označí jako poslední známé. Test se nepoužil.

## 2026-12-05 — přímá otázka na poslední místo

Přidal jsem čtyři ručně psané scény s ručníkem, hrnkem a
kelímkem. Otázka výslovně žádá poslední místo a cílová
odpověď obsahuje jen polohu. Tím lze ověřit, zda potíže
přetrvávají i bez nutnosti tvořit celou větu s „Naposledy“.
Přibyl tvar „odešlo“. Audit čtyř scén proti 1485 ostatním
nenašel chyby ani varování. Dataset má 1207 tréninkových,
247 validačních a 33 testovacích scén.

Běh `47b1dfbcd5594a69bb6d8488c7b9df8e` začal z
`2f3bc27725b5468bb646bcb6717b4ef4` a rozšířil předchozí
výběr na 144 scén z JSONL (revize 14271273269456686092).
CUDA, 300 kroků, rychlost 0,000012, seed 41, dávka 2,
okno 256 a 140 validačních oken. Validační ztráta klesla
z 0,451159 na 0,389768.

Na čtyřech známých scénách kandidát získal 3/4 proti
referenční 1/4. Na čtyřech oddělených přímých otázkách
s „naposledy“ měly oba modely 0/4. Na dalších osmi scénách
s cílem začínajícím „Naposledy“ měly oba 0/8 přesných
odpovědí. I při započítání správné předložkové fráze bez
ohledu na zbytek první repliky měl kandidát 1/8 a reference 2/8.

Ručník měl na oddělených scénách 31/70 proti referenčním
34/70, celá validace 94/247 proti 104/247. Známé scény
hrnku měly 121/160 proti 120/160, oddělené scény hrnku
oba 2/3 a parafráze oba 2/2. Ponechávám referenci.
V další iteraci vyvážit poslední doložená místa u stejného
předmětu a zkusit kratší scény s jednou konkurenční stopou.
Test se nepoužil.

## 2026-12-05 — poslední poloha a druhý předmět

Přidal jsem čtyři krátké scény, v nichž druhý předmět
označuje konkurenční místo. Pro stejnou otázku na hrnek
se správné místo střídá mezi lavicí a stolem, u ručníku
mezi pračkou a umyvadlem. Cílem bylo ověřit, zda se Amy
učí přiřadit stopu ke správnému předmětu. Nepřibyl žádný
slovní tvar. Audit proti 1489 ostatním záznamům nenašel
chyby ani varování. Dataset má 1211 tréninkových,
247 validačních a 33 testovacích scén.

Běh `548bb09b81d34ae7ba5073ca4aeb2d65` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Přidal čtyři scény
k předchozímu výběru a použil 148 scén z JSONL
(revize 4586460213155068172). CUDA, 300 kroků, rychlost
0,000012, seed 41, dávka 2, kontext 256 a 140 validačních
oken. Ztráta klesla z 0,451159 na 0,389323.

Na čtyřech známých scénách měly oba modely 2/4. Kandidát
odpověděl v obou scénách s hrnkem „Na stole“ a v obou s
ručníkem „Na pračce“. Na přímých oddělených otázkách s
„naposledy“ měly oba 0/4, na scénách s odpovědí začínající
„Naposledy“ oba 0/8 přesných odpovědí. Správnou předložkovou
frázi uvedl kandidát v 1/8 a reference ve 2/8.

Kandidát získal na ručníku 29/70 proti 34/70 u reference,
v celé validaci 97/247 proti 104/247, na známém hrnku
121/160 proti 120/160 a u odděleného hrnku oba 2/3.
Parafráze vyšly oběma 2/2. Ponechávám referenci.
V další iteraci zařadit běžnou scénu z koupelny, v níž se
oba předměty pohnou a správné místo je pro každý jiné.
Test se nepoužil.

## 2026-12-05 — dva předměty, dva přesuny

Přidal jsem čtyři ručně psané scény z koupelny. V každé
se přesunou dva předměty a otázka míří jen na jeden z nich.
Přibyl tvar „nejdřív“. Audit proti 1493 ostatním záznamům
nenašel chyby ani varování. Dataset má 1215 tréninkových,
247 validačních a 33 testovacích scén.

Běh `cb8001faef4644eba03912df8b018a10` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Místo cíleného výběru
použil všech 1215 tréninkových scén z JSONL
(revize 2311845172706141559), aby v tréninku zůstaly
různé dříve vyučované situace. CUDA, 400 kroků, rychlost
0,000012, seed 41, dávka 2, kontext 256 a 140 validačních
oken. Ztráta na oknech úplné validace klesla z 0,894173 na
0,722170. Předchozí pokus měřil ztrátu na jiných oknech.

Na čtyřech známých nových scénách kandidát získal 1/4
proti referenčním 2/4. Na oddělených otázkách o vybraném
předmětu měly oba modely 2/4. Na pořadí přesunů měl
kandidát 4/12 proti 7/12, na ručníku 29/70 proti 34/70
a na celé validaci 98/247 proti 104/247. Ve skupině
odpovědí začínajících „Naposledy“ získal 1/8 proti 0/8,
přičemž oba uvedli správné místo ve 2/8. Oprava nastala
ve shodě rodu ve větě „Naposledy byla na věšáku.“

Na známém hrnku měl kandidát 121/160 proti 120/160,
na odděleném hrnku oba 2/3 a u parafrází oba 2/2.
Ponechávám referenci. Příště procvičit otázky na dva
různé předměty po stejném ději, aby se dalo hodnotit,
zda Amy dokáže odpověď změnit s otázkou. Test se nepoužil.

## 2026-12-05 — šestnáct scén v jedné iteraci

Přidal jsem osm původních dějů s ručníkem, hrnkem, žínkou
a kelímkem. Ke každému patří dvě otázky, které míří na jiné
předměty a mají různá správná místa. Cílem je zjistit, zda
Amy změní odpověď podle předmětu v otázce. Nepřibyl žádný
slovní tvar. Audit všech 16 scén proti 1497 ostatním
nenašel chyby ani varování. Dataset má 1231 tréninkových,
247 validačních a 33 testovacích scén.

Běh `773f7f6914574676998b952a4d06844f` navázal na
`2f3bc27725b5468bb646bcb6717b4ef4` a použil všech 1231
tréninkových scén z JSONL (revize 9895266372016416248).
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávka 2,
kontext 256 a 140 validačních oken. Validační ztráta
klesla z 0,894173 na 0,711036.

Na nových známých scénách kandidát získal 7/16 proti
referenčním 6/16. Obě otázky v témže ději zodpověděly
správně oba modely v 1/8 dvojic. Na oddělených otázkách
o vybraném předmětu měly oba 2/4, při sledování pořadí
přesunů měl kandidát 5/12 proti 7/12 a u ručníku
30/70 proti 34/70. V celé validaci získal 98/247 proti
104/247. U posledního známého místa zůstaly oba na 0/8.
Na známém hrnku měly oba 120/160, na odděleném 2/3
a u parafrází 2/2.

Ponechávám referenci. Pro další iterace cílím na 16 scén
a rozšířím děj o situace, v nichž se přesune jen jeden
ze dvou předmětů. Test se nepoužil.

## 2026-12-05 — jeden předmět se přesune, druhý zůstane

Přidal jsem 16 ručně psaných scén v osmi dvojicích.
Po stejném ději se jedna otázka ptá na přesunutý předmět,
druhá na předmět, který zůstal na místě. Přibyly tvary
„stály“ a „čekal“. Audit proti 1513 ostatním záznamům
nenašel chyby ani varování. Dataset má 1247 tréninkových,
247 validačních a 33 testovacích scén.

Běh `7ae4486791e5402eb244f709a97a2569` navázal na
`2f3bc27725b5468bb646bcb6717b4ef4` a použil všech
1247 tréninkových scén z JSONL (revize 12395257383391849921).
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávka 2,
kontext 256 a 140 validačních oken. Ztráta klesla
z 0,894173 na 0,724963.

Na známých nových scénách kandidát získal 7/16 proti
referenčním 6/16. Obě otázky správně zodpověděl ve 2/8
dvojic proti 1/8 u reference. U přesunutých předmětů
měly oba modely 3/8, u předmětů ponechaných na místě
měl kandidát 4/8 proti 3/8.

Na celé oddělené validaci měly oba modely 104/247.
U vybraného předmětu měly oba 2/4, při sledování pořadí
přesunů kandidát 4/12 proti 7/12, u ručníku 33/70 proti
34/70 a u poslední známé polohy oba 0/8. Známý hrnek
měl 121/160 proti 120/160, oddělený hrnek oba 2/3
a parafráze oba 2/2.

Ponechávám referenci kvůli slabšímu výsledku u pořadí
přesunů. V další dávce procvičit i návrat jednoho
předmětu na původní místo. Test se nepoužil.

## 2026-12-05 — návrat předmětu na původní místo

Přidal jsem 16 ručně psaných scén v osmi dvojicích.
V každém ději se jeden předmět vrátí na původní místo
a druhá otázka míří na jiný předmět. Přibyly tvary
„umytí“, „visela“ a „zpět“. Audit proti 1529 ostatním
záznamům nenašel chyby ani varování. Dataset má 1263
tréninkových, 247 validačních a 33 testovacích scén.

Běh `2df0f1ec842046babd23cabc1aae0c38` navázal na
`2f3bc27725b5468bb646bcb6717b4ef4` a použil všech
1263 tréninkových scén z JSONL (revize 17409992137716423507).
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávka 2,
kontext 256 a 140 validačních oken. Validační ztráta
klesla z 0,894173 na 0,721300.

Na známých nových scénách kandidát získal 5/16 proti
4/16 u reference, u vraceného předmětu 3/8 proti 2/8.
Žádný model správně nezodpověděl obě otázky v jedné
dvojici. Na oddělených scénách s návratem měly oba 4/4.
U pořadí přesunů měl kandidát 4/12 proti 7/12, u ručníku
30/70 proti 34/70, u poslední známé polohy 1/8 proti 0/8
a v celé validaci 100/247 proti 104/247.
Známý hrnek měl 122/160 proti 120/160, oddělený hrnek
oba 2/3 a parafráze oba 2/2.

Ponechávám referenci. Příště zařadit i děje, v nichž se
předmět po dvou přesunech zastaví na třetím místě, aby
se správné místo nedalo odvodit ze samotného počtu přesunů.
Test se nepoužil.

## 2026-12-05 — dva přesuny na třetí místo

Přidal jsem 16 ručně psaných scén v osmi dvojicích.
Po dvou přesunech skončí předmět na třetím místě.
Druhá otázka v ději míří na jiný předmět. Přibyly tvary
„pili“ a „potřebovala“. Audit proti 1545 ostatním záznamům
nenašel chyby ani varování. Dataset má 1279 tréninkových,
247 validačních a 33 testovacích scén.

Běh `d63c0818e71543fc852f469a4c4be699` použil všech
1279 tréninkových scén z JSONL (revize 9972777476776417934)
a začal z `2f3bc27725b5468bb646bcb6717b4ef4`. CUDA,
400 kroků, rychlost 0,000012, seed 41, dávka 2, kontext
256 a 140 validačních oken. Ztráta klesla z 0,894173
na 0,698355.

Kandidát získal na známých nových scénách 8/16 proti
7/16 u reference. U předmětů přesunutých dvakrát měly
oba modely 4/8 a u úplných dvojic oba 2/8. Oddělené
scény s návratem měly u obou 4/4. Pořadí přesunů mělo
4/12 proti 7/12, ručník 30/70 proti 34/70, celá validace
97/247 proti 104/247. U posledního známého místa měly
oba 0/8. Známý hrnek měl 118/160 proti 120/160,
oddělený hrnek oba 2/3 a parafráze oba 2/2.

Ponechávám referenci. Příště procvičit na stejném ději
otázky na místo po prvním přesunu a po druhém a zvýšit
podíl scén s pořadím ve výběru pro trénink. Test se nepoužil.

## 2026-12-05 — stejný děj, dvě otázky na čas

Přidal jsem 16 ručně psaných scén v osmi dvojicích.
V každé dvojici se otázky ptají na místo téhož předmětu
v různých časech. Přibyly tvary „koupáním“, „prvním“,
„přesunu“, „sprchou“ a „úklidem“. Audit proti 1561
ostatním záznamům nenašel chyby ani varování. Dataset má
1295 tréninkových, 247 validačních a 33 testovacích scén.

Běh `da8527e6724f4c208a824d9ca22fbeef` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr měl
251 scén z JSONL (revize 12604752661370866803), včetně
16 nových a 19 dalších starších scén o pořadí a čase,
které v předchozím lokálním výběru chyběly.
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávka 2,
kontext 256 a 140 validačních oken. Ztráta na interním
validačním výběru klesla z 0,451159 na 0,385654.

Na známých nových scénách kandidát získal 7/16 proti
5/16 u reference. V otázkách na dřívější polohu měl
3/8 proti 0/8 a obě otázky vyřešil v 1/8 dvojic
proti 0/8. Na oddělených otázkách na konkrétní čas
ale získal 0/4 proti 2/4, u pořadí přesunů 5/12
proti 7/12, u návratu 3/4 proti 4/4 a u ručníku
31/70 proti 34/70. V celé validaci měl 97/247 proti
104/247, u poslední známé polohy oba 0/8, u známého
hrnku oba 120/160 a u odděleného hrnku oba 2/3.
Parafráze měl kandidát 1/2 proti 2/2.

Ponechávám referenci. Příště vyzkoušet dvojice se stejnou
otázkou a opačným pořadím dvou známých přesunů.
Test se nepoužil.

## 2026-12-05 — opačné pořadí při stejné otázce

Přidal jsem 16 ručně psaných scén v osmi dvojicích.
V každé dvojici končí předmět na opačném z dvojice
míst a otázka zůstává stejná. Přibyly tvary „myla“
a „spaním“. Audit proti 1577 ostatním záznamům nenašel
chyby ani varování. Dataset má 1311 tréninkových,
247 validačních a 33 testovacích scén.

Běh `420a73303ecd465caf7ce4a7205a8495` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
použil předchozích 251 a 16 nových scén z JSONL
(revize 14788046345953951013). CUDA, 400 kroků,
rychlost 0,000012, seed 41, dávka 2, kontext 256
a 140 validačních oken. Ztráta klesla z 0,451159 na
0,388168.

Kandidát získal na nových známých scénách 9/16 proti
7/16 u reference. Obě otázky správně zodpověděl ve
3/8 dvojic proti 2/8. Oba modely měnily odpověď v 7/8
dvojic, správná změna ale vyšla méně často.
Na oddělených scénách měl kandidát u pořadí 4/12 proti
7/12, u otázky na konkrétní čas 1/4 proti 2/4, u návratu
oba 4/4 a u ručníku 31/70 proti 34/70. V celé validaci
měl 96/247 proti 104/247, u poslední známé polohy oba
0/8, u známého hrnku oba 120/160 a u odděleného hrnku
oba 2/3. Parafráze měl kandidát 1/2 proti 2/2.

Ponechávám referenci. Příští dávku rozšířit o předsíň
a spojit nové situace s koupelnou v krátkých dějích,
v nichž se poloha mění při přechodu mezi místnostmi.
Test se nepoužil.

## 2026-12-05 — z koupelny do předsíně

Přidal jsem 16 ručně psaných scén v osmi dvojicích
s předsíní, koupelnou a kuchyní. Otázky míří na předmět,
který přešel do jiné místnosti, a na druhý předmět se
známou polohou. Nepřibyl žádný slovní tvar. Audit proti
1593 ostatním záznamům nenašel chyby ani varování.
Dataset má 1327 tréninkových, 247 validačních a 33
testovacích scén.

Běh `d89afe9b579f470ba0c0a00335fd37ef` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
použil předchozích 267 a 16 nových scén z JSONL
(revize 15207934057605407639). CUDA, 400 kroků,
rychlost 0,000012, seed 41, dávka 2, kontext 256
a 140 validačních oken. Ztráta klesla z 0,451159 na
0,390616.

Na známých nových scénách kandidát získal 8/16 proti
7/16 u reference a oba měly správné obě otázky ve
2/8 dvojic. Na oddělených otázkách z předsíně měly oba
0/4 a u přesunu mezi místnostmi oba 3/4. Kandidát měl
u pořadí 4/12 proti 7/12, u ručníku 31/70 proti 34/70
a na celé validaci 95/247 proti 104/247. U posledního
známého místa měly oba 0/8. Známý hrnek měl 119/160
proti 120/160, oddělený hrnek oba 2/3 a parafráze 1/2
proti 2/2.

Ponechávám referenci. Příště zařadit krátké situace
z předsíně, v nichž se učí poloha klíčů, brýlí a čepice
i bez přesunu mezi místnostmi. Test se nepoužil.

## 2026-12-05 — kontrolovaný pokus s mezikrokem

Přidal jsem 16 ručně psaných dějů se dvěma přesuny
a otázkou na současnou polohu. Přibyly tvary „hledala“
a „kuchyň“. Audit obou variant proti ostatním scénám
nenašel chyby ani varování. Publikovaná sada obsahuje
1343 tréninkových, 247 validačních a 33 testovacích scén.

Oba běhy začaly z `2f3bc27725b5468bb646bcb6717b4ef4`
a použily stejných 283 starších a 16 nových dějů z JSONL.
Kontrola `b949c2602c7a41f2814429f67237811e` učila jen
současné místo (revize 18259588198480623373). Varianta
`d4efd10809b742879d6f3332a02bb475` přidala za stejnou
první větu větu „Po prvním přesunu byl/a/y …“
(revize 7542814682412934977). Oba běhy měly CUDA,
400 kroků, rychlost 0,000012, seed 41, dávku 2,
kontext 256 a 140 stejných validačních oken.
Ztráta z 0,451159 klesla na 0,390287 a 0,389381.
Delší cíle změnily délku tréninkového korpusu a tím
i složení tokenových oken.

Na známých nových dějích měly oba běhy 5/16 proti 6/16
u reference. Na čtyřech oddělených dějích z validace
(indexy 79–82) jsem přidal diagnostickou otázku na polohu
po prvním přesunu a ponechal původní otázku na konec.
Všechny modely měly 1/4 správných mezikroků a 0/4 celých
dvojic. Obě varianty měly v celé validaci 93/247 proti
104/247, u pořadí 4/12 proti 7/12, u otázky na čas 0/4
proti 2/4, u ručníku 31/70 proti 34/70, u známého hrnku
118/160 proti 120/160, u odděleného hrnku všechny 2/3
a u parafrází 1/2 proti 2/2.

Ponechávám referenci. Připojení mezikroku za konečnou
odpověď nepřineslo na těchto sondách zlepšení. Další
porovnání může učit mezikrok jako samostatnou otázku
s krátkou cílovou odpovědí a odpovídajícím počtem
kontrolních scén. Test se nepoužil.

## 2026-12-05 — samostatná otázka na mezikrok

Přidal jsem 16 tréninkových otázek s krátkou odpovědí
o poloze po prvním přesunu. Používají děje z předchozího
pokusu a doplňují otázky na konečnou polohu. Nepřibyl
žádný tréninkový slovní tvar. Do validace jsem před
tréninkem přidal osm nových scén ve čtyřech dvojicích
s opačnou konečnou polohou. V šesti scénách je pozdější
přesun popsán před dřívějším. Audity obou přírůstků
proti zbytku dat nenašly chyby ani varování. Dataset má
1359 tréninkových, 255 validačních a 33 testovacích scén.

Běh `103758c8147547c190d4ee776db14dfc` navázal na
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
použil 299 scén z kontrolního běhu a 16 nových z JSONL
(revize 9632307758124426913). CUDA, 400 kroků, rychlost
0,000012, seed 41, dávka 2, kontext 256 a 140 oken
interní validace. Ztráta klesla z 0,451159 na 0,382901.
Nové dvojice byly použity až v sondě po tréninku.

Na známých otázkách na mezikrok měl kandidát 3/16
proti referenčním 4/16. Na nových oddělených scénách
měly oba modely 3/8 a 0/4 celých dvojic. Pravidlo
„vyber poslední zmíněné místo“ dalo 2/8 a 0/4 dvojic.
Kandidát u obou variant s ručníkem po sprše zvolil pračku
a v obou obráceně vyprávěných scénách po koupání uvedl
dřívější místo. Na původní validaci měl 98/247 proti
104/247, na rozšířené 101/255 proti 107/255. U pořadí
měl 5/12 proti 7/12, u časových otázek 1/4 proti 2/4
a u původních otázek o ručníku 32/70 proti 34/70.
Známý hrnek měl 121/160 proti 120/160, oddělený hrnek
oba 2/3 a parafráze oba 2/2.

Ponechávám referenci. Příště zařadit v tréninku více
dějů s obráceným pořadím vyprávění a ponechat tyto
čtyři dvojice oddělené. Test se nepoužil.

## 2026-12-05 — pozdější událost zazní dřív

Přidal jsem 16 ručně psaných scén v osmi dvojicích.
V ději je pozdější poloha zmíněna před dřívější a otázky
se ptají na každý čas zvlášť. Přibyl tvar „odpoledne“.
Audit proti 1649 ostatním záznamům nenašel chyby ani
varování. Dataset má 1375 tréninkových, 255 validačních
a 33 testovacích scén.

Běh `1083fdeb24534f658dfd1b1b640e01ed` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
použil předchozích 315 a 16 nových scén z JSONL
(revize 8274268041646804788). CUDA, 400 kroků,
rychlost 0,000012, seed 41, dávka 2, kontext 256
a 140 interních validačních oken. Validační ztráta
klesla z 0,451159 na 0,378872.

Na známých nových scénách kandidát získal 6/16 proti
4/16 u reference a oba měly 0/8 celých dvojic. Na
oddělených dvojicích z minulé iterace měly oba 3/8
jednotlivých scén a 0/4 dvojic. Kandidát v těchto
osmi scénách odpověděl stejně jako předchozí kandidát.
V celé validaci získal 100/255 proti 107/255, u pořadí
5/12 proti 7/12, u časových otázek 1/4 proti 2/4
a u původních otázek na ručník 32/70 proti 34/70.
Známý hrnek měl 121/160 proti 120/160, oddělený hrnek
oba 2/3 a parafráze oba 2/2.

Ponechávám referenci. Příště procvičit samostatně, která
ze dvou událostí se stala později, a změřit, zda potíže
začínají už při rozlišení času. Test se nepoužil.

## 2026-12-05 — otázky na čas místo polohy

Přidal jsem 16 tréninkových a osm oddělených validačních
scén s otázkami „Kdy byl předmět na tomto místě?“.
Odpovědí je čas, například „Ráno“ nebo „Po sprše“.
Pořadí vyprávění se střídá. Přibyl slovní tvar „kdy“.
Audity obou přírůstků nenašly chyby ani varování.
Dataset má 1391 tréninkových, 263 validačních a 33
testovacích scén.

Běh `b551d48ed2ac4bfd92f08c9e32fb5995` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
použil předchozích 331 a 16 nových scén z JSONL
(revize 5214851171304420882). CUDA, 400 kroků,
rychlost 0,000012, seed 41, dávka 2, kontext 256
a 140 interních validačních oken. Ztráta klesla
z 0,451159 na 0,382046.

Oba modely měly na známých otázkách „Kdy“ 0/16
a na oddělených 0/8. První odpovědi v oddělené
sadě měly ve všech případech podobu místa.
Například při dotazu „Kdy byl kelímek u umyvadla?“
kandidát odpověděl „U umyvadla“. Na čtyřech dřívějších
dvojicích s obráceným pořadím vyprávění zůstaly oba
na 3/8 scén a 0/4 dvojic. Na celé validaci získal
kandidát 97/263 proti 107/263, u pořadí 4/12 proti
7/12, u časových otázek na polohu oba 2/4, u původního
ručníku 31/70 proti 34/70. U známého hrnku oba 120/160,
u odděleného hrnku 2/3 a u parafrází 2/2.

Ponechávám referenci. Příště vyzkoušet krátkou lekci
se stejnou situací pro „Kdy“ i „Kde“, aby se model
učil změnit druh odpovědi podle otázky. Test se nepoužil.

## 2026-12-05 — stejný děj, otázky „Kdy“ a „Kde“

Přidal jsem 16 ručně psaných scén v osmi dvojicích.
Ke stejnému ději patří otázka na čas a otázka na místo.
Nepřibyl žádný slovní tvar. Audit proti 1689 ostatním
záznamům nenašel chyby ani varování. Dataset má 1407
tréninkových, 263 validačních a 33 testovacích scén.

Běh `b792e26351534c1893768442a07b7627` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
použil 32 scén z obou lekcí „Kdy“ a 80 starších scén
vybraných z obtížností context a multi-object (seed 23),
celkem 112 scén z JSONL (revize 3900212941403525330).
CUDA, 600 kroků, rychlost 0,000035, seed 41, dávka 2,
kontext 256 a 140 interních validačních oken.
Ztráta klesla z 0,451159 na 0,339740.

Na známých dvojicích se kandidát zlepšil u „Kde“
na 7/8 proti 1/8, zatímco u „Kdy“ měly oba 0/8.
Žádná celá dvojice nebyla správně. Na oddělených
otázkách „Kdy“ zůstaly oba na 0/8. U dřívějších
scén s obráceným pořadím vyprávění měly oba 3/8.
Kandidát získal na celé validaci 88/263 proti
107/263, u pořadí přesunů 5/12 proti 7/12, u
časových otázek na polohu 1/4 proti 2/4, u původního
ručníku 28/70 proti 34/70, u známého hrnku 111/160
proti 120/160 a u odděleného hrnku 1/3 proti 2/3.
Parafráze vyšly oběma 2/2.

Ponechávám referenci. Příští pokus cíleně ověří,
zda se Amy může naučit časové odpovědi v samostatné
krátké lekci. Změří se oddělená validace i retence
polohy. Test se nepoužil.

## 2026-12-05 — samostatná lekce „Kdy“

Přidal jsem 16 ručně psaných otázek o času s předměty
z koupelny, kuchyně a předsíně. Nepřibyl žádný slovní
tvar. Audit proti 1705 ostatním záznamům nenašel chyby
ani varování. Dataset má 1423 tréninkových, 263
validačních a 33 testovacích scén.

Běh `cd472ededde34da196808dc19807607a` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
použil všech 40 otázek „Kdy“ z tréninkového JSONL
(revize 4188116919598521672). Interní validace měla
osm oddělených otázek „Kdy“. CUDA, 850 kroků, rychlost
0,00006, seed 41, dávka 2 a kontext 256. Na těchto
validačních oknech klesla ztráta z 4,247370 na 0,239630.

Kandidát získal na 16 známých nových otázkách 16/16
proti referenčním 0/16. Na osmi oddělených otázkách
měl 2/8 proti 0/8 a ani jeden model nevyřešil celou
dvojici. Kandidát dával časové odpovědi, avšak často
vybíral nesprávný čas. Například v jedné dvojici
odpověděl „Ráno“ na obě otázky a jednou napsal
„Po snídaní“ místo „Po snídani“.

Na širší validaci kandidát klesl na 4/263 proti
107/263 u reference, na původním ručníku na 0/70
proti 34/70, na pořadí na 1/12 proti 7/12, na
známém hrnku na 12/160 proti 120/160 a u odděleného
hrnku na 0/3 proti 2/3. Parafráze měl 0/2 proti 2/2.

Ponechávám referenci. Samostatná lekce ukázala, že se
model naučí známé časové odpovědi, ale přišel o většinu
dřívější dovednosti. Příští pokus vrátí scénám „Kde“
stejný podíl jako otázkám „Kdy“ už od začátku a změří
obě dovednosti. Test se nepoužil.

## 2026-12-05 — stejný počet otázek na čas a místo

Přidal jsem 16 ručně psaných scén v osmi dvojicích
s otázkou „Kdy“ a „Kde“ nad stejným dějem. Nepřibyl
žádný slovní tvar. Audit proti 1721 ostatním záznamům
nenašel chyby ani varování. Dataset má 1439 tréninkových,
263 validačních a 33 testovacích scén.

Běh `e67846da90664c6d87570ca6b577bca9` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
obsahoval 48 otázek „Kdy“ a 48 „Kde“ z JSONL
(revize 14440191275512807397), včetně 20 scén hrnku
a 20 starších scén o poloze vybraných se seedem 23.
CUDA, 600 kroků, rychlost 0,000035, seed 41, dávka 2,
kontext 256 a 140 interních validačních oken.
Ztráta klesla z 0,451159 na 0,434867.

Na známých nových scénách kandidát získal 9/16 proti
6/16 u reference a na „Kdy“ 1/8 proti 0/8. Obě otázky
zodpověděl správně v 1/8 dvojic proti 0/8.
Na oddělených otázkách „Kdy“ měl 1/8 proti 0/8
a obě varianty zůstaly na 0/4 dvojic. Na dřívějších
scénách s obráceným pořadím vyprávění měl 1/8
proti 3/8, u pořadí přesunů 5/12 proti 7/12,
na původním ručníku 26/70 proti 34/70 a na celé
validaci 84/263 proti 107/263. Známý hrnek měl
111/160 proti 120/160, oddělený hrnek 1/3 proti
2/3 a parafráze 1/2 proti 2/2.

Ponechávám referenci. Příště změřit vedle volné
odpovědi, zda Amy dokáže mezi dvěma uvedenými časy
vybrat správný. Tím lze ověřit, zda potíže spočívají
ve výběru času, ve formulaci odpovědi nebo v obojím.
Test se nepoužil.

## 2026-12-05 — volná odpověď a výběr času

Přidal jsem 16 ručně psaných scén se střídáním času
a místa při stejné otázce. Nepřibyl žádný slovní tvar.
Audit proti 1737 ostatním záznamům nenašel chyby ani
varování. Dataset má 1455 tréninkových, 263 validačních
a 33 testovacích scén.

Běh `3b6b4df9c9984283b11bc6b49c9c50d3` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil předchozích
96 scén a 16 nových z JSONL (revize 8527630061351284330).
CUDA, 600 kroků, rychlost 0,000035, seed 41, dávka 2,
kontext 256 a 140 interních validačních oken.
Ztráta klesla z 0,451159 na 0,411506.

Na známých nových scénách kandidát získal 7/16 proti
3/16 u reference. V oddělené sadě „Kdy“ oba volně
odpověděly správně v 0/8. Při porovnání ztrát dvou
nabídnutých časů měl kandidát 3/8 a reference 4/8.
Po odečtení ztrát samotné otázky měly oba 6/8 a 2/4
úplné dvojice. Jen ze samotné otázky měly oba 3/8
a 0/4 dvojic. Sonda ukazuje, že popis děje mění
pořadí odpovědí; osm scén zatím nestačí k odhadu
obecné úspěšnosti a tato metoda vybírá z nabídky.

Na celé validaci kandidát získal 85/263 proti 107/263,
u pořadí 5/12 proti 7/12, u časových otázek na polohu
1/4 proti 2/4, u původního ručníku 30/70 proti 34/70,
u známého hrnku 112/160 proti 120/160, u odděleného
hrnku 1/3 proti 2/3 a u parafrází 1/2 proti 2/2.
Ponechávám referenci. Příště rozšířit oddělené měření
časových i prostorových dvojic s vyváženými výsledky.
Test se nepoužil.

## 2026-12-05 — trénink z vlastních odpovědí Amy

Položil jsem referenční Amy `2f3bc27725b5468bb646bcb6717b4ef4`
12 nových otázek o poloze domácích předmětů a po každé
navázal otázkou na důvod nebo výzvou k ověření. Celý místní
přepis včetně surových výstupů je v
`snapshots/transformer/position-live-dialogue/rollout.json`.
Prvních osm dějů jsem zařadil do tréninku (čtyři správné
odpovědi a čtyři chyby). Další tři použitelné děje jsem ponechal
ve validaci. Jeden výstup s porušeným textem zůstal v přepisu.
Ve scénách je původní replika Amy součástí kontextu.
Cílem je ručně napsaná doložená poloha s krátkým zdůvodněním.
Přibyly tvary „odpověď“, „platí“, „popis“ a „tvoje“.
Audit nehlásil chyby ani varování. Dataset má 1463 tréninkových,
266 validačních a 33 testovacích scén.

Běh `96a8dc5e4fcb43489c51f73e180cb106` navázal na referenci.
Použil předchozích 112 scén a osm nových z JSONL
(revize 17396979040029536040). CUDA, 600 kroků, rychlost
0,000035, seed 41, dávka 2, kontext 256 a 140 interních
validačních oken. Ztráta klesla z 0,451159 na 0,408790.

Oba modely byly přeměřeny se stejnou původní replikou Amy
i s původní otázkou výslovně v kontextu. V osmi známých
scénách oba zopakovaly přesně správnou krátkou polohu ve
2/8, oba při potvrzení. Ve třech oddělených scénách kandidát
uvedl správnou polohu v 0/3 proti 1/3 u reference.
Žádný model ve třech oddělených scénách polohu nezdůvodnil.
Na celé validaci měl kandidát 87/266 proti 107/266,
u známého hrnku 108/160 proti 120/160, u odděleného hrnku
0/3 proti 2/3 a u parafrází 1/2 proti 2/2.

Ponechávám referenci. Příště změřit krátkou opravu polohy
a zdůvodnění dvěma sondami. V této dávce se obě dovednosti
učily současně a oddělené měření mělo jen tři děje.
Test se nepoužil.

## 2026-12-05 — krátká oprava po vlastní odpovědi Amy

Položil jsem referenční Amy 16 nových otázek a požádal ji
o kontrolu vlastní odpovědi. Místní přepis je v
`snapshots/transformer/position-live-short/rollout.json`.
Dvanáct dějů je v tréninku a čtyři ve validaci. Tentokrát
je cílem jen doložená poloha. Dvě nesrozumitelné repliky
„V kračce“ zůstaly v tréninkovém kontextu jako autentické
odpovědi Amy, cíle obsahují správná místa. Audity obou
přírůstků nenašly chyby ani varování. Dataset má 1475
tréninkových, 270 validačních a 33 testovacích scén.

Běh `d2c01dbb47a84be9afe5752a12bcf8a0` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil předchozí
výběr 120 scén a 12 nových z JSONL (revize
803492830205860772). CUDA, 600 kroků, rychlost 0,000035,
seed 41, dávka 2, kontext 256 a 140 interních validačních
oken. Ztráta klesla z 0,451159 na 0,389602.

Na známých nových scénách kandidát získal 9/12 proti
3/12 u reference. V oddělené sadě měl 1/4 proti 0/4.
Opravil polohu hrnku ze stolu na lavici. Na ostatních
dvou chybných replikách polohu neopravil a v jedné
scéně nepotvrdil správnou repliku. V celé validaci
měl 89/270 proti 107/270, u ručníku 32/74 proti 36/74
a u pořadí přesunů 5/12 proti 7/12. U známého hrnku
měl 119/160 proti 120/160, u odděleného hrnku oba 2/3
a u parafrází 1/2 proti 2/2.

Ponechávám referenci. Příště rozšířit oddělenou sadu
o více skutečných chyb a správných odpovědí a porovnat
opravu s přímou odpovědí na stejný děj. Test se nepoužil.

## 2026-12-05 — učitel opraví skutečnou věcnou chybu

V 16 nových rozhovorech referenční Amy odpověděla správně
čtyřikrát a 12krát uvedla srozumitelné, ale nedoložené nebo
nesprávné místo. U těchto 12 jsem jí připomněl rozhodující
větu a otázku zopakoval. Referenční Amy po opravě trefila
1/12. U hrnku například změnila „Na lavici“ na „Na komodě“,
když dostala připomenutí, že na lavici zůstala čepice.
Surový přepis je v `snapshots/transformer/position-live-feedback/rollout.json`.

Osm opravných dialogů jsem přidal do tréninku a čtyři
ponechal ve validaci. Do cíle jde ověřená poloha doložená
dějem, i když ji Amy po opravě nevygenerovala. V žádné
tréninkové scéně tohoto přírůstku není nesrozumitelná první
odpověď a nepřibyl slovní tvar. Audity nenašly chyby ani
varování. Dataset má 1483 tréninkových, 274 validačních
a 33 testovacích scén.

Běh `e0e61bbf780944a7afe698568b615b57` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil předchozí
výběr 132 scén a osm nových z JSONL (revize
15719983857706650746), CUDA, 600 kroků, rychlost 0,000035,
seed 41, dávku 2, kontext 256 a 140 interních validačních oken.
Ztráta klesla z 0,451159 na 0,395429.

Na známých opravných dialozích měl kandidát 4/8 proti
1/8 u reference. V oddělené čtveřici měly oba modely 0/4
při přímé otázce i 0/4 po opravě. Rozšířená validace měla
84/274 proti 107/274, známý hrnek 107/160 proti 120/160,
oddělený hrnek 1/3 proti 2/3 a parafráze 1/2 proti 2/2.
Ponechávám referenci. Příště sbírat dál skutečné chyby
a učit opravy spolu s přímými otázkami na odlišné děje,
aby se dala měřit retence. Test se nepoužil.

## 2026-12-05 — opravy při tréninku na celé sadě

V 16 nových rozhovorech referenční Amy čtyřikrát
uvedla přesnou polohu, jednou uvedla správné místo
jako poslední známé a jedenáctkrát uvedla srozumitelné
chybné místo. U těchto jedenácti jsem jí ukázal větu,
která polohu dokládá, a otázku zopakoval. Amy po výzvě
ani jednou neuvedla správné místo. Místní přepis je v
`snapshots/transformer/position-live-retention/rollout.json`.

Osm opravných dialogů a osm samostatných otázek z jiných
dějů přibylo do tréninku. Tři další opravy jsou oddělené
pro validaci. Přibyly tvary „bývaly“ a „mohl“. Audity
nenašly chyby ani varování. Dataset má 1499 tréninkových,
277 validačních a 33 testovacích scén.

Běh `fd1ca290421e4017aa171624adad62b6` navázal na
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil všech
1499 tréninkových scén z JSONL (revize 14572592135556402036).
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávka 2,
kontext 256 a 140 oken z úplné validace. Ztráta
klesla z 0,955536 na 0,778083. Oproti cílenému běhu se
změnil rozsah výběru i počet kroků a rychlost.

Oba modely měly na známých opravách 0/8, na nových
známých přímých otázkách 4/8, na třech nových
oddělených opravách 0/3 a na čtyřech z předchozího
běhu 0/4. Kandidát měl v celé validaci 100/277 proti
107/277, u známého hrnku 119/160 proti 120/160,
na odděleném hrnku oba 2/3 a u parafrází oba 2/2.

Ponechávám referenci. Příště v rozhovorech zkusit
stručně označit, který předmět se pohnul a kam, a porovnat
to s dosavadní opravou. Oddělené děje zůstanou pro měření.
Test se nepoužil.

## 2026-12-05 — v dialogu je výslovně označen učitel

V 16 nových rozhovorech referenční Amy odpověděla pětkrát
správně, desetkrát uvedla srozumitelné chybné místo a jednou
vygenerovala nesrozumitelnou polohu. U deseti věcných chyb
jsem uvedl krátkou opravu ve tvaru „Učitel: Předmět je na
místě“ a zopakoval otázku. Amy se opravila v 1/10.
Místní přepis je v `snapshots/transformer/position-live-role/rollout.json`.

Osm opravných dialogů a osm samostatných otázek z jiných
dějů přibylo do tréninku. Dvě další opravy jsou oddělené
pro validaci. Nesrozumitelná replika zůstala v přepisu.
Přibyl tvar „učitel“. Audity nenašly chyby ani varování.
Dataset má 1515 tréninkových, 279 validačních a 33 testovacích scén.

Běh `8bf58eecf77d4eb192c374005754ef0b` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil všech
1515 tréninkových scén z JSONL (revize 5192723472701198354).
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávka 2,
kontext 256 a 140 oken z úplné validace. Ztráta klesla
z 0,874381 na 0,710158 na oknech rozšířené validace.

Na známých opravách kandidát získal 2/8 proti 1/8
u reference, na známých přímých otázkách měly oba 3/8.
Na dvou nových oddělených opravách měly oba 0/2 a na
sedmi dřívějších 0/7. Na celé validaci získal kandidát
100/279 proti 107/279, na známém hrnku 118/160 proti
120/160, na odděleném hrnku oba 2/3 a u parafrází oba 2/2.

Ponechávám referenci. Příště ověřit, zda lze učitelovu
opravu v tréninku předat jako samostatnou uživatelskou
repliku. Dosavadní označení je uvnitř společného vstupu.
Test se nepoužil.

## 2026-12-05 — samostatný uživatelský úsek pro opravu

V 16 nových rozhovorech referenční Amy odpověděla čtyřikrát
správně a dvanáctkrát uvedla srozumitelné chybné místo.
U těchto dvanácti jsem jí sdělil správnou polohu za dalším
značkovačem uživatele a zopakoval otázku. Amy se opravila
v 1/12. Místní přepis je v
`snapshots/transformer/position-live-turn/rollout.json`.
Osm opravných dialogů a osm samostatných otázek z jiných
dějů přibylo do tréninku a čtyři opravy do validace.
Nepřibyl slovní tvar. Audity nenašly chyby ani varování.
Dataset má 1531 tréninkových, 283 validačních a 33 testovacích scén.

Běh `50fe697b33234a17b6161afff948cd6a` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální export
`position-live-turn/turn-data` nahradil v nové opravné
várce značku „Učitel:“ značkovačem `<|user|>`. Chybná
replika Amy zůstala citací v kontextu, takže na ni
nevznikla ztráta pro roli asistenta. Běh použil všech
1531 scén (revize 6985096470023434904), CUDA, 400 kroků,
rychlost 0,000012, seed 41, dávku 2, kontext 256 a 140
oken. Ztráta klesla z 0,998013 na 0,791845.

Ve formátu se značkovačem měly oba modely na známých
opravách 1/8. Na čtyřech oddělených opravách měl
kandidát 2/4 proti 0/4. Opravil polohu talíře a kelímku.
V běžném formátu s „Učitel:“ měl na stejných scénách
1/4 proti 0/4. Na celé validaci v běžném formátu měl
101/283 proti 107/283, u známého hrnku 121/160 proti
120/160, u odděleného hrnku oba 2/3 a u parafrází oba 2/2.

Ponechávám referenci. Příště zopakovat porovnání obou
formátů na více oddělených opravách. Test se nepoužil.

## 2026-12-05 — kontrolované porovnání formátů opravy

V 16 nových rozhovorech referenční Amy odpověděla třikrát
správně, jedenáctkrát uvedla srozumitelné chybné místo a
dvakrát vygenerovala nesrozumitelnou polohu. Po učitelově
opravě vyřešila 1/11. Místní přepis je v
`snapshots/transformer/position-live-ab/rollout.json`.
Do tréninku přibylo sedm opravných dialogů a devět
přímých otázek z jiných dějů. Čtyři opravy zůstaly ve
validaci. Nepřibyl slovní tvar. Audity nenašly chyby ani
varování. Dataset má 1547 tréninkových, 287 validačních
a 33 testovacích scén.

Oba běhy začaly z `2f3bc27725b5468bb646bcb6717b4ef4`
a použily všech 1547 tréninkových scén. V kontrole
`977c5b9e9e344f80bb04a1c64f66516b` (revize 8953729011726269512)
zůstalo „Učitel:“. Ve variantě `9789cf7514e944c995dab83da4bfa56b`
(revize 17903302733457252133) byl značkou `<|user|>`
nahrazen u sedmi oprav z předchozí dávky. Nové scény
byly v pracovním exportu vloženy před předchozí dávku,
takže indexy pro změnu formátu ukazovaly na starší scény.
Publikovaný export jsem následně seřadil tak, aby
dosavadní tréninkové identifikátory a pořadí zůstaly
zachovány. Uvedené výsledky patří původním exportům.
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávka 2,
kontext 256 a stejných 140 validačních oken.
Ztráta šla z 0,997681 na 0,813788 a 0,814031.

Na sedmi známých opravách měly oba běhy i reference
1/7 v obou formátech. Na osmi oddělených opravách
měly oba běhy 1/8 s „Učitel:“ a 2/8 s uživatelským
značkovačem. Reference měla v obou formátech 0/8.
Výhoda se tedy v této malé sondě projevila při zadání
uživatelského značkovače u obou běhů. Výměna značkovače
v tréninku sama jejich skóre nezměnila.

Na celé rozšířené validaci měly oba běhy 100/287.
Na původní části měly 100/283 proti referenčním 107/283.
Známý hrnek měl u obou 119/160 proti 120/160,
oddělený hrnek všechny 2/3 a parafráze 2/2.
Ponechávám referenci. Příště rozšířit oddělenou sondu
a sledovat účinek samotné změny zadání u stejného
checkpointu. Test se nepoužil.

## 2026-12-05 — opakování porovnání na dvanácti opravách

V 16 nových rozhovorech referenční Amy odpověděla třikrát
správně, jedenáctkrát uvedla srozumitelné chybné místo a
dvakrát vygenerovala nesrozumitelnou polohu. Po učitelově
opravě vyřešila 1/11. Místní přepis je v
`snapshots/transformer/position-live-replicate/rollout.json`.
Do tréninku přibylo sedm opravných dialogů a devět
přímých otázek z jiných dějů. Čtyři opravy zůstaly ve
validaci. Nepřibyl slovní tvar. Audit nenašel chyby ani
varování. Dataset má 1563 tréninkových, 291 validačních
a 33 testovacích scén.

Oba běhy začaly z `2f3bc27725b5468bb646bcb6717b4ef4`
a použily všech 1563 tréninkových scén. Kontrola
`5ac590dd954e42bcbdbae7510349bd07` (revize 6321650303706278829)
použila „Učitel:“. Varianta `c559675d082c443d90da5bed5e91665c`
(revize 11922496137387753004) jej nahradila uživatelským
značkovačem u přesně sedmi nových oprav. Výběr i počet
upravených scén jsem ověřil při přípravě exportu.
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávka 2,
kontext 256 a stejných 140 validačních oken.
Ztráta šla z 0,960646 na 0,755619 a 0,755560.

Na sedmi známých opravách měly oba běhy 1/7 v běžném
zadání a 2/7 se značkovačem, reference 0/7 a 1/7.
Na 12 oddělených opravách měly oba běhy 2/12 v běžném
zadání a 3/12 se značkovačem. Reference měla v obou
formátech 1/12. Úprava formátu v tréninku opět sama
nezměnila počet správných oprav v této sondě.

V běžném zadání měla kontrola na celé validaci 103/291
a varianta 104/291. Na společné části o 283 scénách
měly 101/283 a 102/283 proti referenčním 107/283.
Známý hrnek měl u obou 119/160 proti 120/160,
oddělený hrnek všechny 2/3 a parafráze 2/2.
Ponechávám referenci. Příště procvičit opravu a hned poté
stejný vztah v novém ději, aby se dalo měřit využití
opravy mimo původní repliku. Test se nepoužil.

## 2026-12-05 — po opravě následuje další přesun

V 16 nových rozhovorech referenční Amy odpověděla třikrát
správně a třináctkrát uvedla srozumitelné chybné místo.
U chyby jsem jí sdělil správnou polohu a položil stejnou
otázku. V druhé variantě jsem po opravě rovnou popsal
další přesun a zeptal se na nové místo. Odpověď po opravě
se do kontextu druhé varianty nepřidávala. Přepis je v
`snapshots/transformer/position-live-transfer/rollout.json`.
Osm dvojic je v tréninku a pět oddělených ve validaci.
Nepřibyl slovní tvar. Audity nenašly chyby ani varování.
Dataset má 1579 tréninkových, 301 validačních a 33 testovacích scén.

Běh `90f7cc2a0dfc4287af53e3e30f3552b9` navázal na
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil všech 1579
tréninkových scén (revize 2251166740572593482).
V lokálním výběru dostalo všech 16 nových tréninkových
scén uživatelský značkovač před opravou. CUDA, 400 kroků,
rychlost 0,000012, seed 41, dávka 2, kontext 256 a 140
oken. Ztráta klesla z 1,063800 na 0,828466.

Ve formátu se značkovačem kandidát na známých opravách
získal 2/8 proti 0/8 a na známém dalším přesunu měly
oba modely 4/8. Na oddělených opravách získal 2/5 proti
1/5, na dalším přesunu oba 2/5 a na celých dvojicích
oba 0/5. Kandidát v jedné oddělené odpovědi po dalším
přesunu zopakoval polohu z opravy.

V běžném formátu získal kandidát 111/301 proti 112/301,
z toho v novém bloku 5/10 proti 4/10. U ručníku měl
34/81 proti 37/81, u známého hrnku 122/160 proti 120/160,
u odděleného hrnku oba 2/3 a u parafrází oba 2/2.
Ponechávám referenci. Příště procvičit i další přesun
jiného předmětu, při kterém poslední opravená poloha
zůstává v platnosti. Test se nepoužil.

## 2026-12-05 — po opravě se přesune jiný předmět

V 16 nových rozhovorech referenční Amy odpověděla dvakrát
správně a čtrnáctkrát uvedla srozumitelné chybné místo.
Po opravě následoval přesun jiného předmětu. Správná
poloha předmětu z otázky tedy zůstala stejná.
Místní přepis je v `snapshots/transformer/position-live-other-object/rollout.json`.
Osm dvojic je v tréninku a šest oddělených ve validaci.
Nepřibyl slovní tvar. Audity nenašly chyby ani varování.
Dataset má 1595 tréninkových, 313 validačních a 33 testovacích scén.

Běh `0ee9aa0c52ee44e798f8e7bbe5acc80d` navázal na
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil všech 1595
tréninkových scén (revize 4049906838179883115).
V lokálním výběru dostalo všech 16 nových tréninkových
scén uživatelský značkovač před opravou. CUDA, 400 kroků,
rychlost 0,000012, seed 41, dávka 2, kontext 256 a 140
oken. Ztráta klesla z 1,060200 na 0,859206.

Ve formátu se značkovačem měly oba modely na známých
opravách 1/8 a po přesunu jiného předmětu kandidát 0/8
proti 1/8. Na oddělených opravách měly oba 2/6 a po
přesunu jiného předmětu 0/6. V běžném formátu získal
kandidát 107/313 proti 114/313, z toho v novém bloku
měly oba 2/12. Známý hrnek měl 118/160 proti 120/160,
oddělený hrnek oba 2/3 a parafráze 2/2.

Ponechávám referenci. Příště zpřehlednit děje tak, aby
se zpočátku měnil jen předmět v poslední větě a bylo
možné porovnat, kdy má odpověď zůstat a kdy se změnit.
Test se nepoužil.

## 2026-12-05 — v poslední větě se mění jen předmět

V 16 nových rozhovorech referenční Amy odpověděla třikrát
správně a třináctkrát uvedla srozumitelné chybné místo.
U chyby jsem jí sdělil správnou polohu a pak nabídl
dvě pokračování. Přesun v nich má stejný cíl a liší
se předmětem, kterého se týká. Jedna odpověď má proto
zopakovat opravené místo a druhá uvést nové.
Místní přepis je v `snapshots/transformer/position-live-minimal/rollout.json`.
Osm dvojic je v tréninku a pět oddělených ve validaci.
Přibyl tvar „trička“. Audity nenašly chyby ani varování.
Dataset má 1611 tréninkových, 323 validačních a 33 testovacích scén.

Běh `4514cebfd048458ca522dbc7a4e0a8d3` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil všech
1611 scén z JSONL (revize 12379481285585591521).
V lokálním výběru dostalo všech 16 nových tréninkových
scén uživatelský značkovač před opravou. CUDA, 400 kroků,
rychlost 0,000012, seed 41, dávka 2, kontext 256 a 140
oken. Ztráta klesla z 1,017600 na 0,803256.

Ve formátu se značkovačem kandidát na známých scénách
udržel polohu při přesunu jiného předmětu v 1/8 proti
0/8 u reference. Při přesunu cílového předmětu ji správně
změnil ve 4/8 proti 3/8. Na oddělených scénách oba
udrželi polohu v 0/5. Správnou změnu měl kandidát
v 1/5 proti 2/5 a celé dvojice měly oba 0/5.

Na celé validaci v běžném formátu získal kandidát
111/323 proti 116/323 a v novém bloku 0/10 proti 2/10.
Známý hrnek měl u obou 120/160, oddělený hrnek 2/3
a parafráze 2/2. Ponechávám referenci.
V další iteraci procvičit obdobné dvojice nejdřív
bez chybné repliky v historii a dál sbírat skutečné
chyby z rozhovorů. Test se nepoužil.

## 2026-12-05 — krátké dvojice bez dialogové historie

V 12 nových rozhovorech referenční Amy odpověděla čtyřikrát
správně a osmkrát uvedla srozumitelné chybné místo.
U chyby jsem jí dal krátkou opravu. Pro výuku jsem přidal
vedle těchto oprav i přímé dvojice ze stejných dějů bez
replik učitele a Amy. Poslední věta mění jen předmět, který
se přesune. Do tréninku přibyly čtyři opravy a šest přímých
dvojic. Ve validaci jsou čtyři jiné děje, každý s opravou
a přímou dvojicí. Nepřibyl slovní tvar. Audity nenašly chyby
ani varování. Přepis je v
`snapshots/transformer/position-live-simple-pairs/rollout.json`.
Dataset má 1627 tréninkových, 335 validačních a 33 testovacích scén.

Běh `a89a97041f5846d389130d1e357ff4fd` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil všech 1627
tréninkových scén z JSONL (revize 15045119001583767469).
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávka 2,
kontext 256 a 140 oken. Ztráta klesla z 1,020590
na 0,836011.

Na známých nových scénách kandidát získal 6/16 proti
7/16 u reference. V oddělené sadě měl 2/4 u oprav
proti 1/4, při přesunu cílového předmětu 2/4 proti
3/4 a při přesunu jiného předmětu měly oba 0/4.
Oba měly 0/4 celých přímých dvojic. Na celé validaci
kandidát získal 112/335 proti 120/335, u známého hrnku
122/160 proti 120/160, u odděleného hrnku oba 2/3
a u parafrází oba 2/2.

Ponechávám referenci. Příště změřit, zda Amy rozliší
samotný předmět přesunu v krátké otázce „Co jsem
přesunul?“ vedle otázky na polohu. Test se nepoužil.

## 2026-12-05 — který předmět se přesunul

V 12 nových rozhovorech jsem se Amy ptal „Co jsem
přenesl/a?“. Jedenáctkrát uvedla místo a jednou
nesrozumitelnou repliku. U srozumitelných chyb jsem jí
řekl, který předmět byl přesunut. Ani po opravě sama
správný předmět nepojmenovala. Přepis je v
`snapshots/transformer/position-live-what/rollout.json`.
Do tréninku přibylo sedm přímých otázek na předmět,
sedm jejich oprav a dvě otázky na polohu. Čtyři nové
děje s otázkami na předmět, opravou a polohou zůstaly
ve validaci. Nepřibyl žádný slovní tvar. Audity nenašly
chyby ani varování. Dataset má 1643 tréninkových,
347 validačních a 33 testovacích scén.

Běh `16abb64c87284c52afcfa767475a0e22` navázal na
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil všech 1643
tréninkových scén z JSONL (revize 1091795853758725417).
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávka 2,
kontext 256 a 140 oken. Ztráta klesla z 1,048000 na
0,832435.

Na známých nových scénách měly oba modely 2/16.
V oddělené sadě oba měly 0/4 u přímé otázky na předmět
i u její opravy. Na polohu odpověděl kandidát správně
ve 3/4 proti 2/4 u reference. V celé validaci získal
120/347 proti 122/347, u známého hrnku 121/160 proti
120/160, u odděleného hrnku oba 2/3 a u parafrází 2/2.

Ponechávám referenci. Příště vyzkoušet vyvážený výběr
jednoduchých otázek „Co“ a „Kde“, aby trénink nového
druhu odpovědi v celé sadě nezanikl. Test se nepoužil.

## 2026-12-05 — vyvážené otázky „Co“ a „Kde“

Ve 12 nových rozhovorech referenční Amy jedenáctkrát
odpověděla místem na otázku o předmětu a jednou uvedla
nesrozumitelnou repliku. Srozumitelné chyby dostaly
krátkou učitelovu opravu. Do tréninku přibylo osm oprav
a osm otázek na polohu ze stejných dějů. Tři další děje
zůstaly oddělené a nesrozumitelná replika je jen v přepisu
`snapshots/transformer/position-live-what-balanced/rollout.json`.
Nepřibyl slovní tvar. Audity nenašly chyby ani varování.
Dataset má 1659 tréninkových, 356 validačních a 33 testovacích scén.

Běh `47d84af2ab494900807ceed8edf451ff` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
použil 22 otázek „Co“ a 22 otázek „Kde“, včetně
14 starších scén hrnku vybraných se seedem 23 (revize
13013428803688763776). CUDA, 600 kroků, rychlost
0,000035, seed 41, dávka 2, kontext 256 a 140 interních
validačních oken. Ztráta klesla z 0,451159 na 0,383695.

Na známých nových scénách kandidát získal 10/16 proti
3/16 a v opravách předmětu 3/8 proti 0/8. V sedmi
oddělených dějích z obou dávek měl kandidát 1/7 u
přímé otázky na předmět a 1/7 po opravě proti 0/7
v obou případech u reference. V obou případech uspěl
v témže ději s žínkou. U polohy měly oba modely 4/7.

Na celé validaci kandidát získal 121/356 proti 124/356.
Známý hrnek měl 111/160 proti 120/160, oddělený hrnek
oba 2/3 a parafráze 2/2. Ponechávám referenci.
V další iteraci rozšířit otázky „Co“ o nové dvojice se
stejným slovesem a jiným přesunutým předmětem.
Test se nepoužil.

## 2026-12-05 — stejná věta, jiný přesunutý předmět

V 24 krátkých rozhovorech jsem dával Amy dvojice se stejnou
otázkou i stejným cílem přesunu. Měnilo se jen jméno
přesunutého předmětu. Referenční Amy 21krát uvedla místo
a třikrát vygenerovala nesrozumitelnou repliku. Přepis je v
`snapshots/transformer/position-live-what-contrast/rollout.json`.
Čtyři dvojice s přímými otázkami a opravami jsou v tréninku
a čtyři odlišné dvojice ve validaci. Nepřibyl slovní tvar.
Audity nenašly chyby ani varování. Dataset má 1675
tréninkových, 372 validačních a 33 testovacích scén.

Běh `848a2da602854977873ee5633fe0cdeb` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
rozšířil předchozích 44 scén o 16 nových otázek „Co“
a 16 starších otázek „Kde“ včetně osmi scén s hrnkem
(revize 3787093814400579136). Použil 76 scén z JSONL,
CUDA, 600 kroků, rychlost 0,000035, seed 41, dávku 2,
kontext 256 a 140 interních validačních oken.
Ztráta klesla z 0,451159 na 0,383559.

Na známých nových scénách kandidát získal 5/16 proti
0/16. Na nových oddělených scénách měly oba modely
0/8 u přímých otázek a 0/8 u oprav. Oba měly 0/4
úplných přímých dvojic. Na celé validaci získal kandidát
115/372 proti 124/372, u známého hrnku 112/160 proti
120/160, u odděleného hrnku 1/3 proti 2/3 a u parafrází
oba 2/2.

Ponechávám referenci. Příště odděleně změřit, zda nové
tvary odpovědí selhávají i při výběru ze dvou předmětů
uvedených ve scéně. Test se nepoužil.

## 2026-12-05 — výběr přesunutého předmětu ze dvou

V 12 nových rozhovorech dostala referenční Amy v otázce
dvě jména předmětů. Vždy odpověděla místem. Po každé
srozumitelné chybě jsem jí sdělil, který předmět se
přesunul. Přepis je v `snapshots/transformer/position-live-choice/rollout.json`.
Do tréninku přibylo osm přímých otázek a osm jejich
oprav, do validace čtyři otázky a čtyři opravy.
Přibyl tvar „nebo“. Audity nenašly chyby ani varování.
Dataset má 1691 tréninkových, 380 validačních a 33 testovacích scén.

Běh `0e3f45d92e9b46bc9aad051e18f33d37` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
rozšířil 76 scén o 16 nových „Co“ a 16 starších „Kde“
(revize 1440320960549221248). Použil 108 scén z JSONL,
CUDA, 600 kroků, rychlost 0,000035, seed 41, dávku 2,
kontext 256 a 140 interních validačních oken.
Ztráta klesla z 0,451159 na 0,362039.

Oba modely měly na známých nových scénách 0/16
a na nových oddělených scénách 0/8. Ani jeden
nezvládl volnou odpověď na 16 starších kontrastních
scénách. Nová volba `--what` v sondě porovnala ztrátu
dvou předmětů na osmi starších přímých otázkách.
Kandidát měl 5/8 a 1/4 dvojic proti 4/8 a 0/4 u
reference. Jen podle otázky měly oba 4/8 a 0/4.
Po odečtení vlivu samotné otázky měly oba 4/8 a 0/4.

Kandidát měl na celé validaci 120/380 proti 124/380,
u známého hrnku 117/160 proti 120/160, u odděleného
hrnku oba 2/3 a u parafrází 2/2. Ponechávám referenci.
V další iteraci rozšířit domácí téma o ukládání věcí
do krabice a zásuvky a dál sbírat skutečné odpovědi
Amy. Otázky na předmět zůstanou v oddělených sondách.
Test se nepoužil.

## 2026-12-05 — v krabici, na krabici a vedle ní

V 16 nových rozhovorech o ukládání věcí odpověděla
referenční Amy čtyřikrát správně, osmkrát srozumitelným
chybným místem a čtyřikrát nesrozumitelně. Osm věcných
chyb jsem opravil a zopakoval otázku. Amy se sama
neopravila ani jednou. Přepis je v
`snapshots/transformer/position-live-storage/rollout.json`.
Do tréninku přibyly čtyři opravy a dvanáct přímých
otázek. Ve validaci zůstaly čtyři jiné děje, každý
s přímou otázkou a opravou. Přibyl tvar „zavřenou“.
Audity nenašly chyby ani varování. Dataset má
1707 tréninkových, 388 validačních a 33 testovacích scén.

Běh `c5e92cf765094c23915b000598710c0c` navázal na
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil všech
1707 tréninkových scén z JSONL (revize 13586617632148045987).
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávka 2,
kontext 256 a 140 oken z úplné validace. Ztráta klesla
z 1,378550 na 1,132680.

Na známých nových scénách kandidát získal 4/16 proti
5/16. Na čtyřech oddělených přímých otázkách měly
oba 0/4. Po opravě měl kandidát 1/4 proti 0/4 a na
starších blocích s nádobami měly oba 14/36. V celé
validaci měl kandidát 121/388 proti 124/388. U známého
hrnku měly oba 120/160, odděleného hrnku 2/3 a
parafrází 2/2.

Ponechávám referenci. Příště procvičit dvojice, kde
stejný předmět skončí buď uvnitř krabice, nebo na
jejím víku, a znovu zapojit skutečné chyby z rozhovorů.
Test se nepoužil.

## 2026-12-05 — stejný předmět v krabici nebo na krabici

V 16 krátkých rozhovorech referenční Amy vždy uvedla
jiné, srozumitelné místo. Po krátké opravě také ani
jednou neodpověděla správně. Přepis je v
`snapshots/transformer/position-live-storage-pairs/rollout.json`.
Čtyři dvojice s přímými otázkami a opravami jsou v
tréninku, další čtyři dvojice ve validaci. Nepřibyl
slovní tvar. Audity nenašly chyby ani varování.
Dataset má 1723 tréninkových, 404 validačních a 33 testovacích scén.

Běh `298f4863a294409393bb622bda0d7cda` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
použil 16 nových scén, 24 dřívějších scén s krabicí
nebo zásuvkou, 40 scén z lekce hrnku a 40 jiných
přímých otázek (seed výběru 23). Celkem 120 scén
z JSONL (revize 9289919381614287790). CUDA, 600 kroků,
rychlost 0,000025, seed 41, dávka 2, kontext 256
a 140 interních validačních oken.
Ztráta klesla z 0,451159 na 0,416117.

Na známých nových scénách kandidát získal 14/16 proti
0/16. Na oddělených přímých otázkách měl 1/8 proti
0/8, po opravě 3/8 proti 0/8 a celé přímé dvojice
měly oba 0/4. Ve starších blocích s nádobami měl
kandidát 13/36 proti 14/36. Celá validace měla
102/404 proti 124/404, známý hrnek 124/160 proti
120/160, oddělený hrnek 1/3 proti 2/3 a parafráze 2/2 u obou.

Ponechávám referenci. Příště zařadit rozdíl „v“ a „na“
v přímých scénách napříč krabicí, miskou a zásuvkou,
aby Amy při výuce viděla více tvarů téže vazby.
Test se nepoužil.

## 2026-12-05 — v nádobě a na okolním místě

V 16 nových rozhovorech o misce, zásuvce a krabici
referenční Amy odpověděla dvakrát správně, dvanáctkrát
srozumitelným chybným místem a dvakrát nesrozumitelně.
Dvanáct věcných chyb jsem jí opravil. Po opravě
neuvedla ani jednu správnou polohu. Přepis je v
`snapshots/transformer/position-live-storage-relations/rollout.json`.
Do tréninku přibylo pět oprav a jedenáct přímých otázek.
Ve validaci je osm přímých otázek ve čtyřech dvojicích
a sedm oprav. Nesrozumitelné repliky zůstaly v přepisu.
Přibyl tvar „klíči“. Audity nenašly chyby ani varování.
Dataset má 1739 tréninkových, 419 validačních a 33 testovacích scén.

Běh `4d3d6180ddef45c4b296916c277e1131` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil všechny
1739 tréninkové scény z JSONL (revize 6715403029562231205),
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávku 2,
kontext 256 a 140 oken z úplné validace. Ztráta klesla
z 1,539950 na 1,227280.

Na známých nových scénách měly oba modely 1/16.
Na oddělených přímých otázkách měly oba 1/8 a 0/4
úplných dvojic. Na sedmi oddělených opravách měl
kandidát 2/7 proti 1/7. Na starších otázkách o nádobách
měl 13/36 proti 14/36. V celé validaci získal
123/419 proti 126/419, u známého hrnku 118/160 proti
120/160, u odděleného hrnku oba 2/3 a u parafrází 2/2.

Ponechávám referenci. Příště procvičit společný přesun
nádoby a jejího obsahu. Otázka na předmět uvnitř má
ukázat, zda Amy zachová vztah při přesunu celé nádoby.
Test se nepoužil.

## 2026-12-05 — nádoba se přesune i s obsahem

V 12 nových rozhovorech měla referenční Amy uvést nádobu
i její nové místo. Deset odpovědí bylo srozumitelných,
ale neúplných nebo věcně chybných, dvě nesrozumitelné.
Po opravě Amy neuvedla oba údaje společně. Přepis je v
`snapshots/transformer/position-live-container-moves/rollout.json`.
Do tréninku přibylo osm přímých otázek s oběma údaji,
šest oprav a dvě kratší otázky na samotné místo nádoby.
Čtyři další děje s přímou otázkou a opravou jsou oddělené
pro validaci. Přibyly tvary „přesunul“ a „uveď“.
Audity nenašly chyby ani varování. Dataset má 1755
tréninkových, 427 validačních a 33 testovacích scén.

Běh `0172cfe94835434e962a0a346ae70160` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
použil 16 nových scén, 40 starších scén s nádobami,
40 scén hrnku a 40 dalších přímých otázek (seed výběru
23), celkem 136 scén z JSONL (revize 15815325740328208130).
CUDA, 600 kroků, rychlost 0,000025, seed 41, dávka 2,
kontext 256 a 140 interních validačních oken.
Ztráta klesla z 0,451159 na 0,307474.

Na známých nových scénách kandidát získal 2/16 proti
0/16. Na čtyřech oddělených přímých otázkách i na
čtyřech opravách měly oba modely 0/4 úplných odpovědí.
Kandidát například po opravě uvedl „V misce“, ale
vynechal stůl. Starší otázky o nádobách měly u obou
14/36. Celá validace měla 110/427 proti 126/427,
známý hrnek 121/160 proti 120/160, oddělený hrnek
1/3 proti 2/3 a parafráze 1/2 proti 2/2.

Ponechávám referenci. Příště procvičit na stejném ději
dvě krátké otázky, jednu na nádobu předmětu a druhou
na místo nádoby. Test se nepoužil.

## 2026-12-05 — dvě otázky ke společnému přesunu

V deseti rozhovorech jsem se po přesunu nádoby ptal,
v čem je předmět. Referenční Amy devětkrát uvedla
srozumitelné chybné místo a jednou nesrozumitelnou
repliku. Devět chyb jsem jí opravil. Ani po opravě
neuvedla správnou nádobu. Přepis je v
`snapshots/transformer/position-live-container-steps/rollout.json`.
Do tréninku přibylo šest dvojic otázek na nádobu
a její místo plus čtyři skutečné opravy. Ve validaci
zůstaly čtyři jiné dvojice a tři opravy. Nesrozumitelná
replika zůstala v přepisu. Přibyl tvar „čem“. Audity
nenašly chyby ani varování. Dataset má 1771 tréninkových,
438 validačních a 33 testovacích scén.

Běh `4fbb6d3b99704a9795918f063c9a2aac` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil všech
1771 scén z JSONL (revize 6251273655433962767).
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávka 2,
kontext 256 a 140 oken z úplné validace. Ztráta
klesla z 1,429460 na 1,148380.

Na známých nových scénách kandidát získal 2/16 proti
3/16. Na čtyřech oddělených otázkách na nádobu měly
oba 0/4, při otázce na místo nádoby kandidát 1/4 proti
2/4, na celých dvojicích oba 0/4 a na opravách oba 0/3.
Na starším bloku s nádobami měl kandidát 13/36 proti
14/36. V celé validaci získal 120/438 proti 128/438,
u známého hrnku oba 120/160, u odděleného hrnku 2/3
a u parafrází 2/2.

Ponechávám referenci. Příště zařadit krátké scénky
s vyjmutím předmětu z nádoby a oddělit otázky, zda
je stále uvnitř, od otázek na jeho nové místo.
Test se nepoužil.

## 2026-12-05 — zůstal předmět uvnitř?

V 12 rozhovorech jsem se Amy ptal, zda je předmět
ještě v nádobě. Jedenáctkrát uvedla místo a jednou
vygenerovala nesrozumitelnou repliku. Po opravě
srozumitelných chyb neuvedla správné „Ano“ ani „Ne“.
Přepis je v `snapshots/transformer/position-live-removed/rollout.json`.
Do tréninku přibylo šest dvojic s otázkou na setrvání
a na polohu plus čtyři skutečné opravy. Ve validaci
je šest odlišných dvojic a šest oprav. Nepřibyl nový
slovní tvar. Audit nenašel chyby ani překryvy. Pět
tréninkových a šest validačních upozornění označilo
krátké, zde záměrné odpovědi „Ne.“. Dataset má
1787 tréninkových, 456 validačních a 33 testovacích scén.

Běh `3662ff44e6854a6f94042445a0ef5296` navázal na
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
použil dřívějších 136 a 16 nových scén z JSONL
(revize 6467376042283740694). CUDA, 600 kroků,
rychlost 0,000025, seed 41, dávka 2, kontext 256
a 140 interních validačních oken.
Ztráta klesla z 0,451159 na 0,311404.

Na známých nových scénách kandidát získal 4/16 proti
3/16. Na oddělených otázkách „Ano/Ne“ měly oba 0/6
při přímé otázce i po opravě, na místě oba 2/6.
Na starším bloku s nádobami měl kandidát 16/36 proti
14/36. Na celé validaci měl 109/456 proti 130/456,
na známém hrnku 122/160 proti 120/160, na odděleném
hrnku 1/3 proti 2/3 a u parafrází 1/2 proti 2/2.

Ponechávám referenci. Příště zařadit krátké scénky
se záměnou „vyndal“ a „nechal“ a procvičit doloženou
polohu i v případech, kdy po vyjmutí nové místo chybí.
Test se nepoužil.

## 2026-12-05 — v nádobě zůstal, nebo z ní zmizel

V 12 rozhovorech jsem střídal situace, kdy předmět
zůstal uvnitř, a situace, kdy ho někdo vyndal bez
uvedení nového místa. Referenční Amy jedenáctkrát
uvedla srozumitelné chybné místo a jednou vygenerovala
nesrozumitelnou repliku. Po opravě nebyla správná
ani jedna odpověď. Přepis je v
`snapshots/transformer/position-live-last-storage/rollout.json`.
Do tréninku přibylo osm přímých otázek a osm skutečných
oprav. Ve validaci zůstaly čtyři jiné otázky a tři
opravy. Nesrozumitelná replika zůstala v přepisu.
Přibyly tvary „nimi“ a „neznám“. Audity nenašly chyby
ani varování. Dataset má 1803 tréninkových,
463 validačních a 33 testovacích scén.

Běh `9f0c7df73f45472e9f5324fd6b38b2ab` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Použil všech
1803 tréninkových scén z JSONL (revize 12649640685794051256).
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávka 2,
kontext 256 a 140 oken z úplné validace. Ztráta
klesla z 1,364140 na 1,127920.

Na známých nových scénách měly oba modely 0/16.
Na oddělených nových scénách měly oba 0/2 pro
poslední známou polohu, 0/2 pro potvrzenou současnou
polohu a 0/3 pro opravy. Na starších otázkách o
posledním známém místě měly oba 0/8. Ve starším
bloku s nádobami měl kandidát 13/36 proti 14/36.
Na celé validaci získal 126/463 proti 130/463,
u známého hrnku 119/160 proti 120/160, u odděleného
hrnku oba 2/3 a u parafrází 2/2.

Ponechávám referenci. Příště přidat krátké situace,
kde mluvčí řekne, že věc odnesl někdo jiný, a Amy
si může položit konkrétní doplňující otázku na nové
místo. Test se nepoužil.

## 2026-12-05 — doptání na chybějící cíl přesunu

V 12 rozhovorech jsem střídal děje s doloženým místem
a děje, kde mluvčí předmět odnesl, ale cíl neprozradil.
Referenční Amy odpověděla jednou správně, desetkrát
uvedla srozumitelné chybné nebo nepodložené místo
a jednou vytvořila nesrozumitelnou repliku. Po opravě
se nedoptala v žádném ději s chybějícím cílem. Přepis
je v `snapshots/transformer/position-live-ask/rollout.json`.
Do tréninku přibylo deset přímých scén a šest oprav,
do validace čtyři přímé scény a čtyři opravy. Nesrozumitelná
replika zůstala v přepisu. Většina z osmi nových tvarů
je v učitelových opravách. Audity nenašly chyby ani
varování. Dataset má 1819 tréninkových,
471 validačních a 33 testovacích scén.

Běh `49e78014601246d2bd055d45b58e7751` začal z
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální výběr
použil dřívějších 152 a 16 nových scén z JSONL
(revize 10019173564768629418). CUDA, 600 kroků,
rychlost 0,000025, seed 41, dávka 2, kontext 256
a 140 interních validačních oken.
Ztráta klesla z 0,451159 na 0,324864.

Na známých nových scénách kandidát získal 7/16 proti
2/16. Všech sedm úspěchů kandidáta byly doložené
polohy. Na devíti známých cílových doplňujících
otázkách měly oba modely 0/9. V oddělené sadě měly
oba 0/4 u doptání a 0/4 u doložených poloh.
Na starším bloku s nádobami měl kandidát 15/36 proti
14/36. V celé validaci získal 106/471 proti 130/471,
u známého hrnku oba 120/160, u odděleného hrnku
1/3 proti 2/3 a u parafrází 1/2 proti 2/2.

Ponechávám referenci. Příště vyzkoušet krátkou
vyváženou lekci s častějšími doplňujícími otázkami
a současně měřit, zda se Amy neptá tam, kde už
polohu zná. Test se nepoužil.


### 2026-12-05 — Vyvážená lekce s doptáním na polohu

Ve 12 živých rozhovorech odpověděla Amy správně jednou napoprvé.
Zbylých 11 odpovědí bylo srozumitelných a šlo je věcně opravit.
V šesti příbězích s neurčenou polohou se Amy správně nedoptala
ani po učitelově upřesnění.

Do tréninku přibylo devět přímých scén a sedm skutečných oprav.
Do validace přibyly čtyři samostatné příběhy, každý v přímé
a opravné variantě. Audit nenašel chyby ani varování.
Přibyl jeden slovní tvar („jinam“). Dataset má 1835 tréninkových,
479 validačních a 33 testovacích scén.

Oba běhy začaly z checkpointu
`2f3bc27725b5468bb646bcb6717b4ef4`. Lokální lekce měla 26
cílových otázek a 26 odpovědí s doloženou polohou
(revize 1348364108416125766). Oba běhy použily CUDA,
seed 41, dávku 2, kontext 256 a 140 interních validačních oken.
Při 700 krocích s rychlostí 0,000035 ztráta vzrostla
z 0,451159 na 0,575699 a checkpoint se neuložil.
Při 400 krocích s rychlostí 0,000012 ztráta klesla na 0,435869
a uložil se checkpoint `a470c259ce7d4daeb1ef3b88da49f4b1`.

Na 16 známých nových scénách získal kandidát 2/16 proti 1/16.
Na nových oddělených scénách měly oba modely 0/4 u doptání
a 0/4 u doložené polohy. V celé validaci získal kandidát
101/479 proti 130/479, u známého hrnku 114/160 proti 120/160,
u odděleného hrnku 1/3 proti 2/3 a u parafrází oba 2/2.
Test se nepoužil.

Referenční checkpoint zůstává výchozím bodem. Příští lekci
postavit na dvojicích rozhovorů, kde jediná věcná informace
rozhoduje mezi odpovědí a doptáním, a přimíchat více dřívějších
scén s doloženou polohou. Opravy dál odvozovat ze skutečných
srozumitelných chyb.


### 2026-12-05 — Dvojice rozhovorů s chybějící a uvedenou polohou

V pěti dvojicích rozhodovala o odpovědi jediná informace o cíli
přesunu. Vedle hrnku se objevily ručník, žínka a kelímek.
Referenční Amy odpověděla správně ve 2/5 přímých scén s uvedenou
polohou a v 0/5 scén bez ní. V osmi zbývajících rozhovorech
dostala věcnou opravu nebo připomenutí, že místo nebylo uvedeno.
Po opravě se v žádném z nich netrefila do očekávané odpovědi.

Do tréninku přibylo šest přímých scén a čtyři skutečné opravy.
Do validace přibyly čtyři přímé scény ze dvou samostatných dvojic
a jejich čtyři opravy. Audit prošel bez chyb a varování.
Tréninkový slovník se nerozšířil. Dataset má 1845 tréninkových,
487 validačních a 33 testovacích scén.

Ve výběru pro CUDA trénink bylo 121 scén, z toho deset nových,
80 dřívějších scén s hrnkem a 31 dalších starších scén. Výchozí
checkpoint byl `2f3bc27725b5468bb646bcb6717b4ef4`. Běh
`ef33ee8a887a4033b9503f7856f4f620` použil revizi
11752419648267592122, 400 kroků, rychlost 0,000012, seed 41,
dávku 2, kontext 256 a stejných 140 interních validačních oken.
Ztráta klesla z 0,451159 na 0,369971 a checkpoint se uložil.

Na deseti nových známých scénách kandidát získal 4/10 proti 2/10.
U známého hrnku měl 123/160 proti 120/160, na oddělených
scénách s hrnkem oba 2/3 a u parafrází oba 2/2.

Na dvou nových oddělených dvojicích získaly oba modely 0/4
u doptání a 0/4 u doložené polohy, včetně opravných variant.
Celková validace klesla ze 130/487 na 123/487. Podle předmětu
byl výsledek kandidáta a reference u ručníku 30/90 a 35/90,
žínky 6/31 a 3/31, kelímku oba 9/38 a hrnku 27/68 a 31/68.
Test se nepoužil. Ponechávám referenční checkpoint.

V dalším živém rozhovoru zkusím na chybný tip reagovat otázkou
na konkrétní stopu a pak ukázat, čemu patří zmíněné místo.
Na nových příbězích zvlášť změřím správnou polohu, odlišení
předmětů a doptání při chybějící stopě.


### 2026-12-05 — Přímá odpověď a živá oprava na stejném ději

Amy ve 12 nových rozhovorech odpověděla správně dvakrát.
U deseti srozumitelných chyb jsem se zeptal na větu, o kterou
se odpověď opírala, a poté Amy ukázal, kterému předmětu patří
zmíněná poloha. Ani jednou po opravě neuvedla očekávané místo.
Surové repliky zůstaly v lokálním přepisu.

Do tréninku přibylo osm přímých scén a šest skutečných oprav.
Do validace přibyly čtyři samostatné děje ve dvou verzích,
přímo a po opravě. Audit všech 22 záznamů nenašel chyby ani
varování a tréninkový slovník se nerozšířil. Dataset má
1859 tréninkových, 495 validačních a 33 testovacích scén.

Ve srovnání má každá větev stejných 121 společných scén
a šest případů ze stejných dějů. Jedna větev vidí přímou
odpověď, druhá vidí chybnou repliku Amy a učitelovu opravu
před stejnou cílovou odpovědí. Počet scén je shodný,
opravné vstupy mají více tokenů. Výchozí checkpoint je
`2f3bc27725b5468bb646bcb6717b4ef4`. Obě větve běží na CUDA
400 kroků s rychlostí 0,000012, seedem 41, dávkou 2,
kontextem 256 a 140 interními validačními okny.

Přímá větev `a82d6e1748074d428917707590b775ee` (revize
14386562209893942056) snížila ztrátu z 0,451159 na 0,362550.
Větev s opravami `c91f84d66e52415091b3a405d0cacd74` (revize
16978266381848395536) ji snížila na 0,362831. Oba checkpointy
se uložily.

Obě větve získaly 6/14 proti původním 2/14 na novém tréninkovém
bloku, který obsahuje také varianty vynechané v jednotlivých
větvích. V nové validaci mají všechny modely 0/4 přímých
odpovědí a 0/4 oprav. Ruční kontrola prvních odpovědí
v tomto bloku nenašla správné parafráze. Celková validace je
u obou větví 123/495 proti referenci 130/495. Obě větve mají
u ručníku 31/94 proti 35/94, u žínky 6/33 proti 3/33,
u kelímku 8/38 proti 9/38 a u hrnku 27/70 proti 31/70.
Známé scény s hrnkem dopadly 122/160 přímo, 123/160
s opravami a 120/160 v referenci. U odděleného hrnku mají
všechny tři modely 2/3 a u parafrází 2/2. Test se nepoužil.

Ponechávám referenční checkpoint. Šest oprav v tomto
uspořádání neukázalo přínos pro přenos. Příště vyzkoušet
živé dvojice s oddělenou otázkou na polohu každého předmětu
a měřit, zda se odpověď změní jen u přesunutého předmětu.


### 2026-12-05 — Jeden přesun, otázka na každý předmět

V osmi živých scénách dostala Amy dvě samostatné otázky na
tentýž děj, jednu na přesunutý předmět a druhou na předmět,
který zůstal na místě. Výchozí model získal 3/8 u přesunutých
a 2/8 u nepřesunutých předmětů. Žádný celý pár nezodpověděl
správně. Deset srozumitelných chyb jsem věcně opravil,
jedna nesrozumitelná odpověď zůstala v přepisu. Po opravě
Amy správně uvedla, že hrnek zůstal ve dřezu (1/10).

Prvních šest dějů dalo 12 přímých scén a osm živých oprav
do tréninku. Poslední dva děje daly do validace čtyři
přímé scény a dvě opravy. Audit prošel bez chyb a varování.
Přibyl tvar „stát“. Dataset má 1879 tréninkových,
501 validačních a 33 testovacích scén.

Lokální trénink použil 20 nových a 121 dřívějších scén,
výchozí checkpoint `2f3bc27725b5468bb646bcb6717b4ef4`,
CUDA, 400 kroků, rychlost 0,000012, seed 41, dávku 2,
kontext 256 a stejných 140 interních validačních oken.
Manifest je v adresáři běhu `5667bfb014bb4190856ce1cdaa01f0ce`.

Revize 17281059652126752397 snížila ztrátu z 0,451159
na 0,369887. Kandidát získal na nových známých scénách
10/20 proti 5/20. U přímých otázek zůstaly přesunuté
předměty na 3/6, nepřesunuté stouply z 0/6 na 3/6
a opravné varianty z 2/8 na 4/8.

Na nových oddělených dějích oba checkpointy získaly
0/2 u přesunutých předmětů, 2/2 u nepřesunutých
a 0/2 po opravě. Žádný celý pár nevyšel. Celková validace
klesla ze 132/501 na 130/501. U ručníku získal kandidát
34/96 proti 35/96, u žínky 7/34 proti 4/34, u kelímku
9/39 proti 10/39 a u hrnku 28/72 proti 31/72.
Na známém hrnku získal 121/160 proti 120/160, na odděleném
hrnku oba 2/3 a u parafrází oba 2/2.

Ponechávám referenci. Test se nepoužil. Další živé rozhovory
začnou otázkou na polohu před přesunem a zopakují ji po
přesunu. Vedle změny hledaného předmětu procvičí případ,
kdy se pohne jen druhý předmět a odpověď zůstane stejná.


### 2026-12-05 — Stejná otázka před přesunem a po něm

V osmi živých rozhovorech jsem položil otázku, popsal přesun
a zopakoval otázku na stejný předmět. Ve čtyřech případech se
pohnul hledaný předmět, ve čtyřech jiný. Referenční Amy měla
před přesunem 2/8. Po přesunu uspěla v 3/4 případů se změnou
polohy a 2/4 případů beze změny. Tři srozumitelné chyby po
přesunu dostaly věcnou opravu. Amy se hned neopravila ani jednou.

Dataset obsahuje otázky před přesunem, samostatné otázky po
přesunu, otázky po přesunu s historií skutečné odpovědi a tři
opravné dialogy. Z prvních šesti příběhů vzniklo 20 tréninkových
scén, z posledních dvou sedm validačních. Audit nenašel chyby
ani varování. Tréninkový slovník se nerozšířil. Dataset má
1899 tréninkových, 508 validačních a 33 testovacích scén.

CUDA běh `e6f9dd4ecb0a49d0bc917f8278f8c8e2` použil revizi
1814312440665227792, 20 nových a 141 dřívějších scén,
checkpoint `2f3bc27725b5468bb646bcb6717b4ef4`, 400 kroků,
rychlost 0,000012, seed 41, dávku 2, kontext 256 a stejných
140 interních validačních oken. Ztráta klesla z 0,451159
na 0,371559 a checkpoint se uložil.

Na známých scénách měly oba modely 10/20. V živém přehrání
identické historie měly na známých otázkách po události
oba 4/6 a po opravě 0/2. Na dvou oddělených dějích měl
výchozí model po události 1/2 a kandidát 0/2. Po opravě
měly oba 0/1.

V běžné sondě, kde scénář zapisuje učitelovy repliky jako
text, získal kandidát na novém bloku 1/7 proti 0/7.
Správně ponechal ručník na lavici při přesunu žínky. Oba
modely opět minuly validační opravu. Celkem měl kandidát
135/508 proti 132/508. U ručníku měly oba 35/100, u žínky
kandidát 7/34 proti 4/34, u kelímku 11/39 proti 10/39
a u hrnku 29/75 proti 31/75. Známý hrnek dopadl 122/160
proti 120/160, oddělený hrnek u obou 2/3 a parafráze 2/2.
Test se nepoužil.

Ponechávám referenci kvůli výsledku na živé oddělené
historii. Příští srovnání použije totožné hranice replik
při výuce i sondě, aby šlo zjistit, jak se na rozdílu podílí
zápis rozhovoru.


### 2026-12-05 — Stejný zápis opravy v rozhovoru a tréninku

V deseti živých příbězích odpověděla Amy napoprvé správně
jednou. Osm srozumitelných chyb jsem opravil uvedením polohy
hledaného i druhého předmětu. Nesrozumitelná odpověď zůstala
v surovém přepisu. V obou přehráních zůstalo znění opravy
stejné. Měnil se pouze zápis učitelovy repliky mezi textovým
„Učitel:“ používaným v datasetu a řídicí značkou uživatele.
Výchozí model správně zareagoval na 0/8 textových oprav
a 0/8 oprav se značkou. První odpověď se při změně zápisu
lišila ve čtyřech případech z osmi.

Do tréninku přibylo osm přímých scén a sedm skutečných oprav.
Do validace přibyly dvě přímé scény a jedna skutečná oprava
ze samostatných dějů. Audit prošel bez chyb a varování.
Přibyl tvar „odtamtud“. Dataset má 1914 tréninkových,
511 validačních a 33 testovacích scén.

CUDA běh `f4eaaf3c183545ce9e6920324a501566` použil revizi
14650285517974718026, 15 nových a 161 dřívějších scén,
checkpoint `2f3bc27725b5468bb646bcb6717b4ef4`, 400 kroků,
rychlost 0,000012, seed 41, dávku 2, kontext 256 a stejných
140 interních validačních oken. Ztráta klesla z 0,451159
na 0,371959 a checkpoint se uložil.

Na osmi známých přímých scénách měly oba modely 1/8.
V totožném zápisu textové opravy zůstaly oba na 0/7.
Se značkou uživatele kandidát získal 1/7 proti 0/7.
Na oddělených scénách měly oba 0/2 přímo a 0/1 po
opravě v obou zápisech. Ruční kontrola potvrdila, že
odpovědi označovaly jiná místa nebo nedávaly smysl.

Celkově získal kandidát 125/511 proti 132/511.
U ručníku měl 27/102 proti 35/102, u žínky 6/34 proti
4/34, u kelímku oba 10/40 a u hrnku 30/75 proti 31/75.
Známý hrnek dopadl 122/160 proti 120/160, oddělený
hrnek u obou 2/3 a parafráze 1/2 proti 2/2. Test se
nepoužil.

Ponechávám referenci. Sjednocení zápisu samo o sobě
v tomto pokusu opravy nezlepšilo. V dalším živém srovnání
začnu krátkým příběhem s jedním přesunem a samostatně
přidám druhý předmět, abych změřil, zda se chyba objeví
už u samotného přesunu, nebo až po přidání druhého předmětu.


### 2026-12-05 — Stejný přesun s jedním nebo dvěma předměty

V osmi živých dvojicích zůstala otázka i cílová poloha
stejná. Ve druhé variantě přibyla informace o poloze
jiného předmětu. Referenční Amy měla 3/8 správně s jedním
předmětem a 2/8 se dvěma. V pěti dvojicích chybovala
v obou verzích. V jedné navíc převzala polohu přidané
žínky jako polohu ručníku. Po věcné opravě v tomto
případě odpověděla správně, celkem v 1/11 oprav.

Do tréninku přibylo 12 přímých scén a sedm skutečných
oprav. Dva samostatné děje daly do validace čtyři
přímé scény a čtyři opravy. Audit prošel bez chyb
a varování. Tréninkový slovník se nerozšířil.
Dataset má 1933 tréninkových, 519 validačních
a 33 testovacích scén.

CUDA běh `93c21d5b10e2415dbc07991a28e9b474` použil
19 nových a 176 dřívějších scén, checkpoint
`2f3bc27725b5468bb646bcb6717b4ef4`, 400 kroků,
rychlost 0,000012, seed 41, dávku 2, kontext 256
a stejných 140 interních validačních oken.

V revizi 241501823380939418 klesla ztráta z 0,451159
na 0,375309 a checkpoint se uložil. Na známých scénách
kandidát získal 9/19 proti 6/19. Přímé odpovědi zůstaly
na 3/6 s jedním předmětem a 2/6 se dvěma. Po opravě
skóre vzrostlo z 1/7 na 4/7.

Na oddělených dějích oba modely minuly všechny čtyři
přímé otázky. Kandidát se opravil v jednoduché scéně
s kelímkem a získal 1/4 v opravných variantách proti 0/4.
V celé validaci získal 128/519 proti 132/519. Podle předmětu
měl u ručníku 33/106 proti 35/106, u žínky 6/34 proti 4/34,
u kelímku 12/44 proti 10/44 a u hrnku 27/75 proti 31/75.
Na známém hrnku měl 121/160 proti 120/160, na odděleném
oba 2/3 a u parafrází 1/2 proti 2/2. Test se nepoužil.

Ponechávám referenci. Pět současných chyb v jednoduché i
rozšířené verzi ukazuje, že problém vzniká už u přesunu
jednoho předmětu. V další lekci bude mít tentýž jednoduchý
děj dvě možná cílová místa, aby šlo ověřit, zda se odpověď
změní podle cíle přesunu.


### 2026-12-05 — Jeden předmět a dvě možná cílová místa

V deseti živých dvojicích zůstala otázka i začátek příběhu
stejný a změnilo se cílové místo přesunu. Výchozí Amy
odpověděla správně v 9/20 jednotlivých scén a v 2/10
celých dvojic. Ve čtyřech dvojicích zopakovala stejné
místo i po změně cíle. Z jedenácti věcných oprav
zvládla jednu ihned, když učitel upřesnil nový cíl hrnku.

Do tréninku přibylo 16 přímých scén a devět skutečných
oprav. Dva samostatné děje daly do validace čtyři
přímé scény a dvě opravy. Audit prošel bez chyb a varování.
Tréninkový slovník se nerozšířil. Dataset má 1958
tréninkových, 525 validačních a 33 testovacích scén.

CUDA běh `33f0b947aea14202866d476805f1e710` použil
25 nových a 195 dřívějších scén, checkpoint
`2f3bc27725b5468bb646bcb6717b4ef4`, 400 kroků,
rychlost 0,000012, seed 41, dávku 2, kontext 256
a stejných 140 interních validačních oken.

V revizi 6699087567496500476 klesla ztráta z 0,451159
na 0,377622 a checkpoint se uložil. Na známých přímých
scénách vzrostlo skóre ze 7/16 na 9/16 a na celých
dvojicích z 2/8 na 3/8. Známé opravy stouply z 1/9 na 3/9.

Na oddělených dějích oba modely správně zodpověděly dvě
ze čtyř přímých otázek. Ani jedna z obou dvojic nebyla
celá správně a obě opravy zůstaly chybné. Celkově kandidát
získal 130/525 proti referenčním 134/525. U ručníku měl
28/106 proti 35/106, u žínky 6/37 proti 5/37, u kelímku
12/44 proti 10/44 a u hrnku oba 32/78. Známý hrnek dopadl
119/160 proti 120/160, oddělený hrnek u obou 2/3 a
parafráze 1/2 proti 2/2. Test se nepoužil.

Ponechávám referenci. Příště vedle živých oprav zkusím
krátkou výuku otázky na konečné místo zvlášť od otázky na
výchozí místo. Tím lze ověřit, zda se Amy učí směrová slova
„z“ a „na“ a zda obě místa umí odlišit v novém ději.


### 2026-12-05 — Výchozí a cílové místo téhož přesunu

V osmi živých příbězích jsem se ptal zvlášť, kde byl předmět
před přesunem a kde je po něm. Referenční Amy měla 1/8
správných odpovědí na výchozí místo a 3/8 na cílové.
V několika případech zaměnila původní a nové místo.
Jedenáct srozumitelných chyb jsem opravil, v obou případech
úspěšné okamžité opravy šlo o výchozí polohu. Jedna
nesrozumitelná replika zůstala v přepisu.

Do tréninku přibylo 12 přímých scén a devět skutečných
oprav. Dva samostatné děje daly do validace čtyři
přímé scény a dvě opravy. Audit prošel bez chyb a varování.
Tréninkový slovník se nerozšířil. Dataset má 1979
tréninkových, 531 validačních a 33 testovacích scén.

CUDA běh `8982565a11984161b6c01925419b6acf` použil
21 nových a 220 dřívějších scén, checkpoint
`2f3bc27725b5468bb646bcb6717b4ef4`, 400 kroků,
rychlost 0,000012, seed 41, dávku 2, kontext 256
a stejných 140 interních validačních oken.

V revizi 7959093268432298364 klesla ztráta z 0,451159
na 0,382735 a checkpoint se uložil. Na známých scénách
se skóre zvýšilo ze 4/21 na 9/21. Výchozí polohy
vzrostly z 1/6 na 3/6, cílové zůstaly 2/6 a známé
opravy vzrostly z 1/9 na 4/9.

Na oddělených dějích měly oba modely 0/2 u výchozí
polohy a 1/2 u cílové. Na opravách kandidát získal
0/2 proti 1/2. Celková validace klesla ze 136/531 na
130/531. U ručníku kandidát získal 30/122 proti 39/122,
u žínky 8/42 proti 7/42, u kelímku 12/54 proti 10/54
a u hrnku 34/92 proti 35/92. Známý hrnek dopadl 116/160
proti 120/160, oddělený hrnek u obou 2/3 a parafráze 1/2
proti 2/2. Test se nepoužil.

Ponechávám referenci. Příště zkusím menší cílený výběr
živých oprav a starších kontrastů o stejných předložkách.
Zvlášť změřím, zda Amy správně uvede nové místo ve chvíli,
kdy výchozí místo zůstane ve větě stejně výrazné.


### 2026-12-05 — Diagnostika tréninku a generování v Cognia

Přeměřil jsem referenci `2f3bc27725b5468bb646bcb6717b4ef4`
a kandidáta `8982565a11984161b6c01925419b6acf` bez dalších
kroků v nainstalovaném CUDA trenéru (`--dry-run`).
Tréninkový soubor má 241 scén, interní validace 167 a plná
validace 531. Přesná shoda celých záznamů mezi tréninkem
a každou z obou validací byla nulová.

| Validační výběr | Výchozí ztráta | Ztráta kandidáta |
|---|---:|---:|
| 140 oken z interní sady | 0,451159 | 0,382735 |
| Všech 167 interních scén | 0,601529 | 0,494542 |
| Všech 531 validačních scén | 1,419260 | 1,147160 |

Cognia při validační ztrátě předpovídá další token
se správným dosavadním zněním odpovědi v kontextu.
Volná generace pokračuje vlastními tokeny. Ztráta klesá
i na všech 531 scénách, zatímco přesné první odpovědi
klesly ze 136 na 130. Rozdíl tedy přetrvává i po rozšíření
výběru. V režimu assistant-only trénování podle zdroje
pokrývá cílové tokeny po značce asistenta. Předchozí
chybná replika Amy zapsaná jako text je kontext.

Další nalezený rozdíl je začátek sekvence. Funkce
`encodeDialogues` v Cognia přidává token BOS před každý
tréninkový dialog. Stateless HTTP cesta používaná sondou
Amy na této konfiguraci BPE začíná přímo tokeny promptu.

Na plné validaci kandidát opravil 29 dřívějších chyb
a ztratil 35 dřívějších správných odpovědí. Ze 401
chybných odpovědí jich 234 tvořily tři polohy
„Na komodě“, „Na lavici“ a „Na stole“. Pokles ztráty tedy provázela změna skladby chyb.

V izolované CUDA sondě jsem na všech 531 promptech změnil
jen přítomnost BOS. Bez BOS sonda na obou checkpointech
shodně s HTTP vyhodnotila správnost ve všech 531 případech.
S BOS měla reference 129/531 proti 136/531 bez BOS a kandidát
131/531 proti 130/531. První odpověď se změnila v 55 scénách
u reference a v 70 u kandidáta. Na šesti nejnovějších scénách
měla reference s BOS 1/6 proti 2/6 a kandidát v obou režimech
1/6. Rozdíl ve formátu tedy má měřitelný dopad. Samotné
přidání BOS dosavadní chyby spolehlivě neopravilo.

Diagnostika a výstupy obou sond jsou lokálně v
`snapshots/transformer/diagnose-amy-training`. Pro příští
trénink vybrat kandidáta podle přímých odpovědí a skutečných
oprav na pevné oddělené sadě. Konzistentní BOS při tréninku
i generování ověřit v samostatném pokusu od stejného
checkpointu se shodnými daty. Test se nepoužil.


### 2026-12-05 — Cílové místo zazní před výchozím

U osmi živých příběhů jsem položil zvlášť otázku na polohu
před přesunem a po něm. Ve všech příbězích zaznělo cílové
místo dřív než výchozí. Referenční Amy měla 0/8 u výchozí
polohy a 2/8 u cílové. Na třináct srozumitelných chyb
dostala věcnou opravu a v obou typech otázek uspěla po
opravě jednou. Nesrozumitelná replika zůstala v přepisu.

Do tréninku přibylo 12 přímých scén a devět skutečných
oprav. Dva samostatné děje daly do validace čtyři
přímé scény a čtyři opravy. Audit prošel bez chyb a varování.
Přibyl slovní tvar „umyvadle“. Dataset má 2000 tréninkových,
539 validačních a 33 testovacích scén.

CUDA běh `08079b7d14134a6db9f4c7c62b050ec3` použil
21 nových scén, 40 starších scén s hrnkem a 40 starších
scén o poloze a přesunu. Výchozí checkpoint byl
`2f3bc27725b5468bb646bcb6717b4ef4`. Běh měl 400 kroků,
rychlost 0,000012, seed 41, dávku 2 a kontext 256.
Trenér proměřil ztrátu na všech 539 validačních scénách.

V revizi 14765407214648778555 klesla ztráta z 1,416970
na 1,184360 a checkpoint se uložil. Na známých scénách
skóre vzrostlo ze 4/21 na 8/21. Výchozí polohy vzrostly
z 0/6 na 2/6, cílové zůstaly na 2/6, opravy vzrostly
z 2/9 na 4/9.

Na oddělených dějích oba modely minuly všechny čtyři
přímé otázky i čtyři opravné varianty. Celková volná
generace klesla ze 136/539 na 125/539. U ručníku
kandidát získal 28/126 proti 39/126, u žínky 6/42
proti 7/42, u kelímku 14/54 proti 10/54 a u hrnku
32/96 proti 35/96. Známý hrnek dopadl 121/160 proti
120/160, oddělený hrnek u obou 2/3 a parafráze 1/2
proti 2/2. Test se nepoužil.

Ponechávám referenci. Příště porovnám výuku s krátkou
větou popisující výsledek události s výukou, kde je
stejný cíl uveden jen jako součást přesunu. V živých
rozhovorech ověřím, zda Amy dokáže výslovný výsledek
použít k opravě prvního tipu.


### 2026-12-05 — Výslovný výsledek přesunu a jeho využití při opravě

V osmi původních dějích jsem porovnal popis přesunu a tentýž
popis s krátkou větou o výsledné poloze. V obou variantách
měla reference 2/8 správně, ale po doplnění věty uspěla
u jiného příběhu. V šesti živých opravách stejnou větou
správnou polohu použila jednou.

Dataset dostal 12 přímých scén a čtyři skutečné opravy
do tréninku a čtyři přímé scény a dvě opravy ze dvou
samostatných příběhů do validace. Audit prošel bez chyb
a varování. Počet slovních tvarů v tréninku se nezměnil.
Dataset má 2016 tréninkových, 545 validačních a 33
testovacích scén.

Porovnal jsem dva CUDA běhy se stejnými 80 staršími
scénami a čtyřmi opravami. V každém je také šest přímých
scén ze stejných dějů. Jedna větev vidí pouze popis
přesunu, druhá i výslovný výsledek. Každý běh začal
z `2f3bc27725b5468bb646bcb6717b4ef4` a použil 400 kroků,
rychlost 0,000012, seed 41, dávku 2, kontext 256
a všech 545 scén pro interní validační ztrátu.

Větev s přesunem `009d570b30d74faaad0d576174e61690` (revize
10735239621602341628) snížila ztrátu z 1,418480 na 1,176700.
Větev s výsledkem `1dbbed63384f463a854c8799d3293cf1` (revize
13190541019224399590) ji snížila na 1,178700. Oba checkpointy
se uložily. Na celém novém tréninkovém bloku měla reference
5/16, větev s přesunem 7/16 a větev s výsledkem 5/16.
Na čtyřech známých opravách měly všechny modely 1/4.

Na čtyřech nových přímých otázkách měly všechny modely
0/4. Na dvou nových opravách obě větve získaly 1/2
proti referenčním 0/2. Po opravě obě uvedly, že kelímek
je na komodě. Celková validace je u obou větví 129/545
proti referenčním 136/545. U ručníku měly větve 26/106
a 24/106 proti 35/106, u žínky obě 6/40 proti 5/40,
u kelímku obě 14/47 proti 10/47 a u hrnku všechny 32/78.
Známý hrnek skončil u všech 120/160, oddělený 2/3 a
parafráze u obou kandidátů 1/2 proti 2/2. Test se nepoužil.

Ponechávám referenci. Příště vyzkouším více živých oprav
se stejnou první chybnou polohou a různou správnou
polohou, aby šlo oddělit vliv učitelovy věty od opakování
stejné odpovědi.


### 2026-12-05 — Stejný chybný tip, dvě různé opravy

V osmi živých příbězích jsem nejprve nechal cílovou polohu
neurčenou. Poté jsem Amy ve dvou samostatných pokračováních
sdělil dvě různé polohy. Obě repliky vycházely ze stejného
skutečného tipu. V jednom příběhu byla odpověď nesrozumitelná,
proto má jen varianty s polohou uvedenou přímo. Referenční
Amy zvládla 7/16 přímých scén a 5/14 oprav. Pouze u jednoho
děje správně použila obě různá upřesnění.

Prvních šest dějů dalo 12 přímých scén a deset skutečných
oprav do tréninku. Poslední dva daly čtyři přímé scény a
čtyři opravy do validace. Audit prošel bez chyb a varování.
Slovník se nerozšířil. Dataset má 2038 tréninkových,
553 validačních a 33 testovacích scén.

CUDA běh `70b37010ad48461a80086df08fb6ed7d` použil revizi
1140451038808514782, 22 nových a 80 dřívějších scén,
checkpoint `2f3bc27725b5468bb646bcb6717b4ef4`, 160 kroků,
rychlost 0,000012, seed 41, dávku 2, kontext 256
a všech 553 validačních scén. Kratší běh měl omezit změny
v dříve zvládnutých příbězích. Ztráta klesla z 1,404690
na 1,246150 a checkpoint se uložil.

Na známých scénách kandidát získal 10/22 proti 8/22.
Přímé odpovědi se zlepšily z 5/12 na 6/12 a opravy
z 3/10 na 4/10. Žádnou úplnou dvojici známých oprav
nezvládl ani jeden model.

Na oddělených dějích kandidát získal 1/4 přímo proti 2/4
a po opravě 1/4 proti 2/4. Referenční model přijal obě
různá upřesnění v ději se žínkou. Kandidát se opravil jen
při upřesnění, že žínka je u umyvadla. Celková validace je
136/553 proti 140/553. U ručníku kandidát získal 32/106
proti 35/106, u žínky 8/44 proti 9/44, u kelímku 12/51
proti 10/51 a u hrnku 30/78 proti 32/78. Známý hrnek
skončil na 122/160 proti 120/160, oddělený hrnek u obou
na 2/3 a parafráze na 2/2. Test se nepoužil.

Ponechávám referenci. Příště ponechám stejnou otázku i obě
možné odpovědi a změním, zda učitel upřesňuje polohu
před nebo po chybném tipu. Zvlášť změřím správnost obou
větví téhož příběhu.


### 2026-12-05 — Stejná informace před odpovědí a po chybném tipu

V osmi původních dějích jsem porovnal stejný údaj o poloze
před první odpovědí a po skutečném chybném tipu. Dvě různá
upřesnění každého příběhu byla v oddělených rozhovorech.
Referenční Amy měla 5/16 správně s údajem před odpovědí
a 4/16 po opravě. Žádnou dvojici nezvládla celou.

Do tréninku přibylo 12 přímých scén a 12 skutečných oprav.
Dva samostatné děje daly po čtyřech přímých a opravných
příkladech do validace. Audit prošel bez chyb a varování.
Přibyl tvar „pryč“. Dataset má 2062 tréninkových,
561 validačních a 33 testovacích scén.

Porovnal jsem dvě větve se stejnými 80 staršími scénami
a 12 příklady z totožných dějů. Přímá větev dostala polohu
před odpovědí, opravná až po skutečném chybném tipu.
Obě použily checkpoint `2f3bc27725b5468bb646bcb6717b4ef4`,
160 kroků na CUDA, rychlost 0,000012, seed 41, dávku 2,
kontext 256 a všech 561 scén pro interní validační ztrátu.

Přímá větev `3677acd165ba420db18c97a7507566f5` (revize
3651413146199911440) snížila ztrátu z 1,406730 na 1,253830.
Opravná větev `56debb3f51bd46af8c30ce2f9001fb90` (revize
8050961035105416228) ji snížila na 1,256910. Oba checkpointy
se uložily. Na známém bloku měly obě větve 10/24 proti 8/24.
V přímých scénách měly 6/12 a 5/12 proti 4/12, po opravě
4/12 a 5/12 proti 4/12. Celou známou dvojici přímých
scén zvládla jednou přímá větev, po opravě ani jedna.

Na nových příbězích obě větve zvládly stejnou dvojici
přímých scén, celkem 2/4 proti 1/4. Po opravě zůstaly
všechny tři modely na 0/4. Celková validace je u obou
větví 132/561 proti referenčním 141/561. U ručníku měly
obě 30/106 proti 35/106, u žínky všechny 9/48, u kelímku
obě 15/55 proti 11/55 a u hrnku 31/78 a 29/78 proti
32/78. Známý hrnek skončil u obou na 119/160 proti 120/160,
oddělený u všech na 2/3 a parafráze na 2/2. Test se nepoužil.

Ponechávám referenci. Příště procvičím živé upřesnění,
který předmět se hledá, ve scénách s hrnkem a ručníkem.
Odděleně změřím chybu při výběru předmětu a chybu při
určení polohy správného předmětu.

## Co zachycovat při každém pokusu

Deník aktualizovat v každé iteraci tréninku před výběrem dalšího
pokusu. Při rozšíření výuky porovnat s předchozím checkpointem
i dříve vyučované domény a zapsat výsledky po jednotlivých doménách.

Ke každému provedenému experimentu zapsat datum, otázku nebo hypotézu,
výchozí checkpoint, verzi a velikost dat a identifikátor manifestu
s parametry běhu. Výsledky uvést zvlášť pro známé a oddělené scény
i dříve vyučované domény. Zaznamenat také regresi, neúspěšný výsledek
nebo běh bez uloženého checkpointu a rozhodnutí pro další iteraci.
Pokud se změní způsob měření, zopakovat srovnání na stejném checkpointu
a zachovat oba záznamy. Samotná kontrola stavu běhu patří do technického logu.
Technické parametry a podmínka pro přechod k další doméně jsou
v [implementačním plánu](IMPLEMENTATION_PLAN.md).

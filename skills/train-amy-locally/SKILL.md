---
name: train-amy-locally
description: Run targeted local Cognia training for Amy after errors in Czech home dialogues. Review failed scenes, repair faulty labels, add original contrasting examples, and select checkpoints using held-out answers.
---

# Cílený trénink Amy

V repozitáři Amy si přečti poslední pokus v `docs/AMY_DIARY.md` a podmínku
pro postup v `docs/IMPLEMENTATION_PLAN.md`. Začni od posledního ověřeného
checkpointu. Pro srovnání použij stejný tokenizer, formát a validační sondu.

V nové řadě Amy začni s lekcí `starter_cup` a navazuj jen na její
nové checkpointy. Přidávej v každé iteraci malé ověřené várky vlastních
scén. Při doloženém přenosu a opakované stagnaci zkus další podobnou
doménu. Před změnou i po ní přeměř předchozí domény na stejných
validačních scénách. Dosavadní šestici z původní řady zachovej pro
historické srovnání. Přehled experimentu je v `docs/DATASET.md`.

1. Z reportu `training/probe_home_dialogue.py` vyber jednu opakující se chybu.
   Přečti pozorování, otázku, očekávanou odpověď i první odpověď modelu.
   Pokud je chybné nebo nejednoznačné zadání, oprav scénu či cílovou odpověď.
   Opravu ve validaci ponech ve validaci a přeměř výchozí checkpoint.
2. Když je tréninková scéna správně označená a Amy ji mine, vrať ji do krátkého
   cíleného běhu spolu s příklady opačných odpovědí a částí dříve zvládnutých
   scén. Když Amy mine správně označenou validační scénu, ponech ji oddělenou.
   Napiš několik vlastních tréninkových scén pro stejný vztah s jiným dějem,
   slovosledem a okolními detaily. Ověř překryv se všemi oddělenými sadami
   a pročti každý nový příklad. Pro audit JSONL použij dostupný skill
   `validate-cognia-datasets`.
3. V aktuální lekci upřednostni tematický blok `infer_cup_location`.
   U otázky „Kde je hrnek?“ procvič odvození polohy ze zájmen, přesunů
   a toho, které předměty zůstaly na místě. Pokud známe jen poslední
   polohu, odpověď může uvést „Naposledy byl…“. Když chybí i použitelná
   stopa, Amy se může doptat. Při srovnání checkpointů zachovej původní
   validační odpovědi včetně „Nevím“. Piš krátké přirozené situace
   z domova, každou jednotlivě.
4. Pro krátký lokální běh použij `training/train_language.py` a ulož manifest
   v adresáři běhu pod `snapshots/transformer`. Pokud několik běhů na stejných
   datech opakuje stejnou chybu, změň tréninkové příklady nebo způsob jejich
   výběru. Pokud Cognia kandidáta kvůli ztrátě neuloží, zaznamenej výsledek
   jako běh bez checkpointu a bez změřené přesnosti kandidáta.
5. Porovnej první odpovědi výchozího a nového checkpointu na stejné validaci,
   na známých scénách a u parafrází. Zkontroluj zvlášť cílovou chybu, obě
   polohy a odpovědi „Nevím“. Pokles ztráty sám o sobě nestačí k výběru.
   Při výměně validační sady ji zmraz před výběrem checkpointu a zopakuj
   srovnání obou modelů. Testové scény ponech mimo trénink a použij je
   k ověření podmínky pro postup podle implementačního plánu.

## Iterativní výzkum

Každý experiment začni otázkou vycházející z konkrétní chyby. Zapiš,
jakou změnu zkoušíš a podle čeho poznáš, že pomohla. Kde to jde, měň
jednu podmínku a porovnej výchozí a nový checkpoint stejnou sondou.
Pokud se podmínek změní víc, zaznamenej je a nepřisuzuj výsledek jen
jedné z nich.

Podle výsledku rozhodni, jestli pokus zopakovat, změnit postup nebo
ponechat dosavadní checkpoint. Zlepšení, které má ovlivnit další fázi
výuky, potvrď na nových oddělených scénách. Ukládej verzi dat, parametry
běhu a výsledky tak, aby srovnání šlo zopakovat.

## Laboratorní deník a dataset pro Hugging Face

Aktualizuj `docs/AMY_DIARY.md` po každém provedeném experimentu.
Zapiš datum, hypotézu, výchozí checkpoint, verzi a velikost dat a odkaz
na manifest s parametry. Uveď přesné skóre na známých a oddělených
scénách i při kontrole dříve vyučovaných domén. Zachyť také neúspěšné
pokusy, regrese a běhy bez checkpointu. Připoj rozhodnutí pro další běh.
Samotné kontroly stavu ponech v technickém logu.

Druhým cílem tréninku je připravovat český dataset pro budoucí zveřejnění
na Hugging Face. Při rozšiřování piš pestré původní scény v aktuální
doméně. Zachovej původ příkladů, dohledatelné verze dat, jasné podmínky
pro licenci a oddělené sady pro trénink, validaci a test. Pro budoucí
kartu datasetu zaznamenej, co každá fáze učí, jak se měří výsledky a
kde Amy zatím selhává.

Po změně scén obnov JSONL a manifest podle `docs/DATASET.md`.
Pro cílený běh lze vybrat obtížnost a dovednost z JSONL. Porovnávej
výsledky na celé validaci a zaznamenej výběr tréninkových příkladů.

Pro první lekci nové řady procvičuj stávající slovní tvary. Další lekce
rozšiřuj postupně o malou skupinu užitečných nových slov a procvič je
ve více různých situacích. Před zařazením scén porovnej jejich tvary
s předchozí verzí tréninkového splitu. Pro kontrolní běhy zachovej
stejný tokenizer. Při měření přenosu rozliš známé tvary od případů,
které obsahují tvary mimo trénink.

Při pokusu s Chroma coby startovací sadou trénuj nejprve pouze na
vybraných výpovědích Chroma. Pak předej checkpoint jako inicializaci
pro samostatný běh na scénách Amy. Do druhé fáze nezařazuj výpovědi
Chroma ani je nepoužívej v replay. Před vyhodnocením ověř původ korpusu
obou fází a změř stejnou oddělenou validaci před druhou fází i po ní.

Jsme v počáteční fázi. Dokumentuj přechod od nekonzistentních odpovědí
k odpovědím opřeným o pozorování i v nových scénách. Tento přenos je
první ověřitelný krok k souvislému uvažování a základ pro pozdější
trénink složitějších schopností. Pokrok dokládej výsledky na oddělených
scénách a uváděj rozsah toho, co daná zkouška měří.

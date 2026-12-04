---
name: train-amy-locally
description: Run targeted local Cognia training for Amy after errors in Czech home dialogues. Review failed scenes, repair faulty labels, add original contrasting examples, and select checkpoints using held-out answers.
---

# Cílený trénink Amy

V repozitáři Amy si přečti poslední pokus v `docs/AMY_DIARY.md` a podmínku
pro postup v `docs/IMPLEMENTATION_PLAN.md`. Začni od posledního ověřeného
checkpointu. Pro srovnání použij stejný tokenizer, formát a validační sondu.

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
3. U otázky „Kde je hrnek?“ procvič odlišné odpovědi i při stejné zmínce
   o místě. Hrnek může skutečně být ve dřezu, může stát jinde nebo jeho
   poloha může chybět. „Nevím“ patří k poslednímu případu. Zachovej krátkou
   přirozenou češtinu a piš jednotlivé situace bez mechanického dosazování.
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

Do deníku zapiš chybu, zvolenou změnu, skóre po jednotlivých sadách a
checkpoint pro pokračování. Uveď i případnou regresi na dříve zvládnutých
scénách.

# Amy — hybridní multimodální Cognia 8 laboratoř

[Vývojový deník Amy](docs/AMY_DIARY.md) zachycuje pokusy, změny ve výuce a
výsledky, které rozhodly o dalším postupu.

Lokální výzkumná aplikace pro postupné sestavení hybridu:

`kamera + mikrofon -> DPSH funkční centra -> hybridní adaptér -> samostatně trénovaný Transformer -> řeč / bezpečný akční návrh`

První milník obsahuje:

- webovou konzoli s kamerou, mikrofonem, stavem center a virtuální chemií;
- bezpečný výstup akcí pouze jako návrhy (`STOP`, `MOVE`, `TURN`, `LOOK`, `SPEAK`);
- lokální český hlas přes Windows TTS;
- validovatelný DPSH model funkčních center v `cognia/amy_brain.cognia`;
- snapshoty běhového stavu v `snapshots/`;
- kurikulum pro samostatný Transformer od slov a krátkých vět k jednoduché gramatice;
- zřetelné oddělení funkčních korelátů od tvrzení o biologickém mozku nebo vědomí.

## Spuštění

```powershell
.\scripts\validate.ps1
.\scripts\start.ps1
```

Potom otevřete `http://127.0.0.1:8765`. Kamera a mikrofon se aktivují až po
stisku příslušného tlačítka a souhlasu prohlížeče.

## Snapshot

Samostatný český Transformer spustíte příkazem
`python training/train_language.py --stage 0 --steps 20`.
Stupeň zahrnuje i předchozí lekce. Pro přechod na vyšší stupeň předejte
předchozí `language.ctm` přes `--init`. Pro nestandardní instalaci použijte
`--bin-dir` s cestou ke složce obsahující Cognia CLI. Stupeň 0 obsahuje
jen jednotlivá slova a má vlastní validační a testovací slova. Stupeň 1
přidává dvouslovná spojení. Mini-kurikulum slouží k ověření trénovacího postupu.

Česká sada v `training/data` vychází z běžných věcí a situací. U stejného
předmětu přechází od slova „hruška“ k popisu „zelená hruška“, větě
„Rozkrojím zralou hrušku.“ a rozhovoru „Dáš si půlku hrušky? Prosím jen
malý kousek.“ Věty jsou napsané jednotlivě. Nové
validační a testovací lekce používají vlastní seznamy předmětů.

Domácí lekce pokrývají kuchyni, koupelnu, pokoj a obývák. Každá obsahuje
slova, krátké popisy, běžné činnosti a otázky s odpověďmi. Jedno téma
vyberete například příkazem
`python training/train_language.py --lesson kuchyne --stage 5 --sequence-length 24 --steps 20`.
Pro navázání na existující model přidejte `--init cesta.ctm`.
Trénovací okno se prodlužuje s obtížností lekce. Pro vlastní experiment ho
můžete určit pomocí `--sequence-length` v bajtových tokenech.

Příkaz `python training/train_curriculum.py --through-stage 2` spustí
postup od slov přes dvouslovná spojení po jednoduché věty. Každá lekce
začíná z checkpointu předchozí lekce schváleného validací Cognia.
Pokud Cognia checkpoint neschválí, postup se u dané lekce zastaví.

Checkpoint lze vyhodnotit na oddělené testovací sadě příkazem
`python training/train_language.py --stage 2 --evaluate --init cesta.ctm`.
Výsledná ztráta a perplexita jsou v `training.log` příslušného běhu.
Výchozí skóre nenatrénovaného modelu získáte volbou `--random-baseline`
se stejnou lekcí, délkou okna a seedem jako u vyhodnocení checkpointu.

Vygenerovaný checkpoint můžete vyzkoušet doplněním textu:

```powershell
.\scripts\generate.ps1 -Artifact .\snapshots\transformer\<run-id>\language.ctm -Prompt 'Vidím'
```

Snapshot lze vytvořit tlačítkem ve webu nebo příkazem:

```powershell
.\scripts\snapshot.ps1
```

Runtime snapshot ukládá stav center, chemii, poslední senzorické hodnoty,
události a verzi schématu. Transformerové checkpointy budou samostatně v
`snapshots/transformer/<run-id>/`; DPSH artefakty v
`snapshots/dpsh/<run-id>/`. Velká data a checkpointy se nemají commitovat.

## Současná hranice

Cognia 8 umí referenční skutečnou kameru a tok DPSH–Transformer–DPSH, ale její
instalovaná dokumentace stále označuje obecné supervised trénování DPSH a
libovolnou produkční tříenginovou kompozici jako blokované. Tento projekt proto
nepředstírá hotový biologický mozek: web a kontrakty jsou spustitelné nyní,
Transformer se trénuje samostatně a jednotlivé Cognia části se zapojují přes
veřejné runner kontrakty v dalších milnících.


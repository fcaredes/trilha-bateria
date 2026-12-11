# Trilha da Bateria — instruções para o Claude Code

App de estudo de bateria no estilo Duolingo, para um menino que já toca e precisa de motivação. É irmão do app "Trilha da Guitarra" (outra pasta, outro repositório): mesmas regras de UX, mesma régua de XP e a mesma Disputa. Os pais aprovam a passagem de nível com uma senha. Tudo em português do Brasil.

Leia também: `docs/curriculo.md` (20 níveis, com a fonte de cada item, e as decisões do pai), `docs/ux.md`, `docs/design.md` (estilo e cadeia de revisão) e `docs/banco-de-dados.md` (Firebase e Disputa junto com a guitarra). As apostilas de referência estão em `docs/Modelos/` (MCB.pdf tem 180 MB e é digitalizado: não abrir inteiro).

## Regras que não mudam

- **Sem etapa de build no app publicado.** O app é o `index.html` (HTML + CSS + JS), mais `sw.js`, `manifest.webmanifest` e `icons/`. Abre direto no navegador; publicado como site estático (GitHub Pages).
- **Tema claro fixo.** Laranja `#ea580c` (`--pri`), dourado `#ffc928` para "agora" e "concluído", vermelho `--bad` só para erro.
- **Uma ação principal por tela**, embaixo. Durante a execução nada exige toque: o app conta, acende e avança sozinho.
- **Letra grande para o que se lê de longe** (contagem, D/E, peça da vez). O celular fica a 1–2 m.
- **Nunca tirar XP nem punir erro.** O "De novo" é sempre livre.
- **Não quebrar o progresso salvo.** Chave do `localStorage`: `trilha-bateria-v1`. Campo novo entra em `blank()`; formato mudou → migração em `fixS`.
- **Nada protegido:** sem músicas de artistas, sem amostras de som gravadas. Levadas e viradas são originais ou padrões de domínio comum (rudimentos da PAS, levadas tradicionais), sempre com fonte no currículo. Não inventar regra didática: o pai quer fonte.
- **Toda mudança no app → aumente `VERSION` no `sw.js`.**
- **XP na mesma régua da guitarra** (lição +10, dourado +5, meta do dia +10, quiz até +10 em 2 por dia, prova +50; minutos = metrônomo ligado). Não mudar sem mudar nos dois apps.

## Como o código está organizado (index.html)

| Bloco | O que faz |
| --- | --- |
| `PC` | Peças: `K` bumbo, `S` caixa, `X` aro (cross-stick), `H` chimbal fechado, `O` aberto, `P` chimbal de pé, `R` condução, `C` ataque, `T`/`U` tons, `F` surdo; com nome e posição na pauta |
| `G` | Levadas (`rk1..`, `sb1..` samba, `bai1..` baião, `bos`, `fnk`, `shf`, `jz`, `o54`, `o78`…): `{n, sub, beats, bars, b (estilo da base), bpm:[min,desafio], v:{peça: 'x.X.g.o'}, lead}`. Caracteres: `x` batida, `X` acento, `g` ghost, `o` aberto, `.` nada |
| `RU` | Rudimentos (40 da PAS, os usados): fichas com mão `D`/`E`, `>D` acento, `fD` flam, `rD` drag, `zD` buzz, `-` pausa |
| `FI` | Viradas: cada uma com `g` = levada em que entra (é reamostrada na subdivisão da levada) |
| `LE`, `FIGS` | Leitura (figuras e linhas de partitura) |
| `OU` | Ouvido (`ret`, `est`, `clv`, `eco`…) |
| `BLOCKS` | Os 20 níveis: `m` rudimentos, `g` levadas, `f` viradas, `l` leitura, `o` ouvido, `days`, `prova`; `comp` (19, Monte sua levada) e `rev` (20, show final) |
| `METERS`, `BAS`, `CT` | Compassos liberados por nível; progressões da base |
| `mkBars`, `exGroove`, `exRud`, `exFill`, `exLine` | Transformam os dados num exercício `{sub, beats, meter, bars:[[batidas por casinha]], rud?, fill?}`; batida = `{p, d força, h 'D'/'E'/'pé', gr 'f'/'r'/'z'}` |
| `Bd` | Síntese Web Audio de cada peça (bumbo, caixa, aro, tons, chimbal com corte do aberto, condução, ataque, flam/drag/buzz) |
| `KIT`, `kitSVG`, `staffSVG`, `gridHTML`, `stickHTML` | Kit de destro visto de cima, partitura de bateria (um compasso), grade de 16 casinhas, caixa com as duas baquetas animadas (rudimentos) |
| `M` | Metrônomo (lookahead) — `M.start({bpm, sub, cb, band})` |
| `bandStep` | Base (baixo nas batidas do bumbo + acordes) |
| `MIC` | Escuta: RMS em blocos de 256, limiar calibrado no compasso de contagem (só clique), `score(exp, stepDur)` = % das batidas no tempo, tirando a latência (mediana) |
| `P`, `setupPlayer`, `playerStart`, `playerStep`, `playerStop` | Player: compasso de contagem, acende peça/mão, grava as batidas esperadas em `P.exp`, resultado em `P.res` |
| `buildLesson`, `buildTreino`, `buildRev`, `vLesson`, `renderAct` | Motor de lições (passos `info`, `warm`, `see`, `play`, `ear`, `earx`, `mont`, `quiz`); fases `ready`/`run`/`seen`/`judge`. Com microfone ligado, o "judge" mostra "% das batidas no tempo"; sem ele, "Saiu limpo?" |
| `S`, `blank()`, `save()`, `fixS` | Estado do aluno (`rud`, `grv`, `fil`, `ler`, `ouv`, `best`, `mic`, `view`, `comp`…) |
| `FB`, `grp*`, `vDisputa`, `vJoin` | Disputa no Firebase **`trilha-guitarra`** (mesmo projeto e placar `g/{código}/m/{uid}` da guitarra, com `inst:'bateria'`). Se a regra ainda não aceitar `inst`, `grpPush` grava sem ele |
| `rudExplain`, passo `explain` | "Entender" (1º passo do rudimento): demo devagar com a explicação de cada tempo; partitura com D/E sob as notas |
| `PCAT`, `pracGroups`, `GSTY` | Praticar: cards (Levadas, Mãos, Viradas, Quiz) → grupos que abrem e fecham (`UI.pcat`, `UI.pgrp`, ações `pcat`/`pgrp`); mãos agrupadas por `FAM` (família PAS) |
| `mascot(mode,w)` | Mascote: caixa com rosto, bracinhos e baquetas (`idle`, `hop`, `cheer`). Ícones em `icons/` gerados dele |
| `vHome`, `vPrac`, `vMetro`, `vEu`, `vProva`, `vPais` | Telas |
| `A` | Ações de clique (`data-act` + `data-arg`) |

O `index.html` é montado a partir de partes durante o desenvolvimento, mas o arquivo publicado é ele mesmo: edite o `index.html` direto.

## Pendências

1. Publicado em https://fcaredes.github.io/trilha-bateria/ (repositório `fcaredes/trilha-bateria`, branch `main`). Para publicar de novo: aumentar `VERSION`, commit e `git push`. `docs/Modelos/` (apostilas) fica fora do git.
2. **Regras do Firestore** com `'inst'`: publicadas no console em 2026-12-11 (iguais a `docs/firestore.rules`). Mudou o arquivo → publicar de novo no console (não há `firebase` CLI; o Chrome do pai já está logado).
3. **App da guitarra:** prompt pronto em `docs/mudancas-app-guitarra.md`.
4. Currículo: viradas de samba/baião, drag paradiddle e double ratamacue esperam a transcrição da MCB (`docs/Modelos/mcb/`, páginas 31–91; mapa no fim de `docs/curriculo.md`).

Regras de mão (destro): prato com a direita; caixa, aro e ghost notes com a esquerda quando a levada tem prato (`mkBars`). No kit, cada peça tem chip D (direita) e E (esquerda); os pés aparecem como sola em cima do pedal.

## Testes

```bash
pip install playwright numpy && python -m playwright install chromium
python tests/smoke_test.py            # percorre trilha, as 105 lições dos 20 níveis, praticar, metrônomo, Eu e prova; falha com erro de JS
python tests/make_test_audio.py       # gera tests/batidas.wav (batidas em colcheia a 80 bpm)
python tests/smoke_test.py --mic      # escuta com o microfone falso do Chromium: exige ≥ 70% no tempo
```

`index.html?test` expõe `window.T` (`S`, `UI`, `A`, `P`, `MIC`). Antes de dizer que algo está pronto: testes + screenshots 390×844 olhados + agente `design-reviewer` para mudança visual.

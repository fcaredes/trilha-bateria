# Mudanças no app da guitarra (para a Disputa com a bateria e o Praticar novo)

Copie o prompt abaixo e cole no Claude Code **aberto na pasta do app da guitarra**.

---

```
Leia o CLAUDE.md. O app irmão "Trilha da Bateria" (https://fcaredes.github.io/trilha-bateria/, repositório fcaredes/trilha-bateria) usa o MESMO Firebase "trilha-guitarra" e o mesmo placar g/{código}/m/{uid}, acrescentando o campo inst:'bateria'. Faça, nesta ordem:

1. Placar: em myStats()/grpPush, grave também inst:'guitarra'. Se a gravação falhar com erro de permissão (regra antiga sem 'inst'), tente de novo sem o campo inst antes de tratar como "fora do grupo" (o app da bateria faz assim em grpPush).

2. Ranking (vDisputa/dRow): ao lado do nome, mostre uma etiqueta pequena do instrumento: "guitarra" (azul claro, fundo #e7f0ff, texto #1c4f9c) ou "bateria" (fundo #ffedd5, texto #9a3412). Documento sem inst = guitarra. CSS de referência (do app da bateria):
   .inst{font-style:normal;font-size:11px;font-weight:800;padding:2px 7px;border-radius:8px;margin-left:6px;vertical-align:2px;background:#ffedd5;color:#9a3412}.inst.guitarra{background:#e7f0ff;color:#1c4f9c}

3. Convite: na tela vJoin e no texto de compartilhar do grupo, acrescente uma linha: "Toca bateria? Abra https://fcaredes.github.io/trilha-bateria/ e use 'Tenho um código' com o código CÓDIGO." O link ?d= continua abrindo a guitarra.

4. docs/firestore.rules: na lista hasOnly do placar, acrescente 'inst':
   hasOnly(['name','wk','xpw','xp','minw','mint','st','lv','upd','goal','req','inst'])
   Avise o pai para publicar as regras pelo console do Firebase (Firestore → Regras → Publicar).

5. Praticar (pedido do pai): cada card (Escalas, Acordes, Técnicas, Bases…) abre uma tela com os exercícios em GRUPOS que abrem e fecham (acordeão), só um aberto por vez, o primeiro já aberto, com o número de itens e de dourados no cabeçalho do grupo. Agrupe por família (ex.: escalas por tipo, técnicas por grupo grp, acordes por tipo). Referência: vPrac/pracGroups/PCAT e o CSS .acc/.ag/.agh no index.html do app da bateria.

6. Metrônomo: os botões de compasso bloqueados (cadeado + número) não podem vazar do botão: .hs com flex-wrap no metrônomo e svg do cadeado com 14px.

Depois: aumente VERSION no sw.js, rode os testes, tire screenshots 390×844, passe pelo design-reviewer, e publique.
```

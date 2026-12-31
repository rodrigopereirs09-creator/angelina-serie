**ENCERRADO em 31/12/2026 a pedido do Rodrigo: não produzir mais episódios longos. e4 e e5 viraram Shorts (fila em `ideias.md`).**

# Episódios longos (horizontal, 8 a 10 minutos)
O desenho, a trilha, os efeitos, as legendas e as capas estão prontos. Falta só a voz: um episódio por noite, com os 20 créditos grátis do dia (entram às 21h de São Paulo).
**Nunca menos de 8 minutos**: o Rodrigo quer monetizar. O motor já garante o mínimo e o `montar.py` para se ficar menor.

| Arquivo | Nº | Título no YouTube | Situação | Publicação |
|---|---|---|---|---|
| e1 | L2 | Tem um monstro na nossa cama. A gata jura que tem. | publicado | 29/12/2026, https://www.youtube.com/watch?v=fRnhqGogMgA |
| e2 | L3 | Sumiu a borboleta dela. Todo mundo virou suspeito. | publicado | 30/12/2026, https://www.youtube.com/watch?v=Kdre3iUTlGY |
| e3 | L4 | A gata declarou guerra aos pombos da janela | publicado | 31/12/2026, https://www.youtube.com/watch?v=drET3Jm_q2M |
| e4 | L5 | 3 da manhã: a corrida que ninguém pediu | cancelado, vira Short | |
| e5 | L6 | A gata avaliou o nosso trabalho. Fomos demitidos. | cancelado, vira Short | |

(L1 é "O Navio", feito e publicado em outro lugar.)

## Descrições
- e1: Embaixo do cobertor mora uma coisa. Tem cinco cabeças e nenhuma tem olho. A Angelina chama de Pezão. O Rodrigo chama de pé.
- e2: A borboleta de brinquedo sumiu e a detetive Angelina não vai deixar ninguém sair da casa. Nem a mosca.
- e3: Eles chegam às nove, fazem barulho e julgam. A janela é dela. Isso é guerra.
- e4: Narração ao vivo, pit stop, replay e um humano no meio da pista. Tudo no corredor, às três da manhã.
- e5: Uma casa não anda sozinha. Alguém tem que mandar. Hoje é dia de avaliar os funcionários.

Fim de toda descrição: linha em branco e `#gatos #humor #gateiros #desenhoanimado`. Não usar #shorts.

## Comentários para fixar
- e1: O seu gato também caça pé de madrugada? Conta aqui.
- e2: Qual foi o lugar mais absurdo onde você achou o brinquedo do seu gato?
- e3: Time Angelina ou time pombo?
- e4: Que horas começa a corrida aí na sua casa?
- e5: Que nota o seu gato daria para você?

## Passo a passo (um episódio por noite)
1. Pegar o primeiro "sem voz" da tabela.
2. `vidiq_daily_credits_claim`. Depois `vidiq_voiceover_generate` com `dialogue` = conteúdo exato de `longo/falas_<ep>.json` e `quoteOnly: true`. Se passar de 20 créditos ou do saldo, parar. Nunca comprar nada.
3. Gerar com `maxCredits` igual à cotação. Acompanhar com `vidiq_job_poll` e salvar o JSON do resultado em `res.json`.
4. Baixar o `audioUrl` (assets.vidiq.com) como `fala.mp3`. `pip install --break-system-packages faster-whisper` se faltar.
5. `cd longo && python3 montar.py <ep> fala.mp3 res.json` (leva uns 8 minutos; usar timeout de 600000 ou segundo plano) e depois `python3 confere.py <ep>` (uns 3 minutos).
6. Conferir: `saida/<ep>-folha.jpg`, duração de 485 s ou mais e pelo menos 85% de falas reconhecidas. Palavra curta ("Três!") que a transcrição escreve diferente não é erro. Fala trocada, cortada ou no lugar errado é.
7. O vídeo precisa ter menos de 95 MB para o GitHub. Subir num ramo novo `envio-<ep>` (`saida/<ep>.mp4` e capa), nunca no `main`.
8. `vidiq_video_upload` com a URL raw do ramo. `vidiq_upload_image` com a capa. `vidiq_social_post_draft_create`: canal UCTjYxAPBsPj93U2xZ_whxrg, público, categoria 15, capa em `thumbnailImageId`, 12h de São Paulo do dia seguinte.
9. Conferir o rascunho e publicar com `vidiq_social_post_publish`. O vidIQ grátis aceita 3 envios por dia: se recusar por limite, tentar de novo às 5h10.
10. Atualizar a tabela acima (com voz, data) no `main`, commit com autoria genérica e push.

**Cuidado com o horário:** em 28/12 o vidIQ aceitou o `publishAt` do rascunho, mas ele sumia ao reler com `vidiq_social_post_draft_get`. Se acontecer de novo, não publicar antes da hora: marcar com `send_later` para 12h e publicar nesse momento.
Em 29/12 aconteceu de novo com o e2, mesmo regravando o horário com `draft_update`.
Em 30/12 o horário sumiu também com o e3: envio marcado com `send_later` para as 12h.
Em 31/12 o vidIQ recusou publicar às 12h00 porque o `publishAt` do e3 já tinha passado: ele estava guardado, só não aparecia na leitura. Ao publicar na hora, antes tirar o horário com `draft_update` (`publishAt: null`, `privacyStatus: public` e os demais campos) e usar a revisão nova.

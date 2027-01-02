# Como fazer um episódio de "A Vida Segundo Angelina"

Público: adultos que têm gato. Humor da vida real com gato, sem cara de historinha infantil.
Formato: vertical 1080x1920, 25 a 30 segundos no total, já com a tela final (cerca de 3 s). 5 a 6 cenas, 6 a 9 falas curtas. Se passar de 32 segundos, cortar fala antes de publicar.

## Personagens
- A = Angelina: gata cinza, peito e patas brancas, coleira vermelha. Sapeca, dona da casa, nunca culpada.
- R = Rodrigo: óculos redondo, barba, suéter claro. Tenta mandar, sempre perde.
- C = Camila: cabelo comprido, óculos gatinho verde, vestido verde. Quase sempre defende a gata.
- T = Ted: yorkshire de 3 anos, menor que ela. Vive pirraçando a Angelina para brincar. Animado, inocente, nunca maldoso. Ela finge que não suporta e no fundo adora.
- D e M = os donos do Ted, que vêm de visita: ele grisalho, camiseta branca e correntinha; ela de cabelo longo cacheado com mechas. Aparecem pouco, uma ou duas falas: o foco é sempre Angelina x Ted. Não dizer na tela quem são nem usar nome.
- V = veterinária (usa a voz da Angelina, o tom é corrigido sozinho). W = aluno (voz Diego).

## Limites
Só situações leves de casa e gato. Nada de marcas, famosos, política, religião, saúde, dinheiro real, brigas de casal, gato machucado, palavrão, nem fatos da vida ou do trabalho deles que não estejam em `ideias.md` ou em episódios já publicados. Obedecer à regra do fim de `ideias.md`.

## Roteiro
0. Pegar a primeira história livre da "Fila de Shorts" de `ideias.md` e marcar lá o episódio em que foi usada. Só Shorts: não fazer mais episódios longos.
1. Gancho: a cena 1 já mostra a Angelina aprontando ou diante do problema, com movimento no primeiro segundo. A primeira fala é dela, tem até 6 palavras e já entra no conflito. Proibido abrir com "Oi", "Boa noite", "Eu sou a Angelina", explicação do cenário, conversa só dos humanos ou tela escura e parada. Título em 2 linhas curtas.
   - Bom: "Um centímetro." com a pata no copo. Ruim: "Boa noite. Eu sou a Angelina. E este é um copo."
   - O título do vídeo no YouTube cria curiosidade e não entrega o final.
2. Uma situação só, escalada em 3 passos, virada no fim. Pode citar episódios antigos (Cleide, a mosca).
3. Não repetir tema nem fala de `episodios.md`. Falas inéditas e naturais, português do Brasil falado.
4. A última cena (END, "Tchau, humano! Segue a gente!") entra sozinha, com a capa do episódio ao fundo.
5. Capa obrigatória: `EPS.novo.capa=(e,S)=>{...}` desenha o momento mais engraçado (Angelina grande + o objeto da história), sem contar a virada. O motor põe o título do episódio por cima. Assim a miniatura não sai igual em todos os vídeos. Deixar livre y de 130 a 460 (título) e de 1400 a 1600 (legenda).

## Passos
0. Data livre: conferir também a coluna Publicação de `episodios.md`. O vidIQ mostra como "completed" e sem data os vídeos já enviados que o YouTube ainda vai publicar. Nunca usar uma data que já esteja na tabela.
1. Escrever `motor/novo.js` com `EPS.novo={t:[linha1,linha2],mus:0..9,sc:[cenas]}`. Exemplos completos de cena: `EPS.copo` até `EPS.jantar` em `motor/ep.js` e, com o Ted, os arquivos de `motor/eps/`. Guardar cada episódio novo também em `motor/eps/NN-nome.js`.
   - Cena: `{m:clima, d:duração mínima opcional, L:[[quem,texto,pausa opcional]], x:S=>[[efeito,tempo]], f(e,S){desenho}}`. `e` = segundos na cena; `S.a[i]`/`S.b[i]` = início/fim da fala i.
   - Climas: sneak, drama, cute, win, office, panic, sleep, sad, none.
   - Efeitos: pop slide fall crash boing pour chime yawn paf type zoom drip splash buzz creak door engine nhac burp scratch wood.
   - Cenários: coz() sala() bedroom(noite) hall() tiles() kit(); objetos: sofa pic clock pillow duvet door tub bowl box castle carrier laptop desk glass.
   - Angelina: sit walk run loaf rei back splay lickpose head clo. Ted (`motor/ted.js`): tsit tbow trun tloaf thead bola. Pessoas: person('R'|'C'|'V'|'D'|'M',x,y,escala,{e,brow,gx,gy,mouth,wide,lid,arm}).
   - Legenda ocupa y de 1400 a 1600: não pôr rosto nem ação importante ali. Título ocupa y de 130 a 460 nos 2 primeiros segundos.
2. Vozes no vidIQ, `vidiq_voiceover_generate` com `dialogue` (um turno por fala, na ordem, com a fala final do END por último).
   - Angelina 33B4UnXyTNbgLmdEDh5P | Rodrigo CstacWqMhJQlnfLPxRG4 | Camila RGymW84CSmfVugnA5tvA | Diego rpNe0HOx7heUulPiOEaG
   - Ted usa a voz do Rodrigo, D usa a do Diego e M usa a da Camila: `vozes.py` acerta sozinho. O Rodrigo aprovou em 01/01/2027: Ted só acelerado em 1.2 (tom e velocidade juntos), D e M naturais. Nunca esticar o áudio deles, porque fica robótico. No vidIQ, cada voz é um só `speaker`, mesmo fazendo dois personagens.
   - Emoção em inglês entre colchetes no início do turno: [childlike, playful] [whispers] [giggles] [indignant] [laughs]. Os colchetes não vão para `novo.js`.
   - Só créditos grátis: `vidiq_daily_credits_claim` e depois `quoteOnly`. Teto de 12 créditos por episódio.
3. Baixar o mp3 (assets.vidiq.com) e rodar `motor/fazer.sh fala.mp3 "dur1,dur2,..." NN-nome-do-episodio`.
4. Abrir `motor/folha.jpg` e conferir: ninguém cortado, legenda legível, cena bate com a fala, a cena 1 cumpre o gancho e a tela final mostra a história. Corrigir e rodar de novo.
5. Conferir as falas por transcrição (faster-whisper, modelo small). Fala que não bater é regravada ou trocada.
6. Registrar em `episodios.md`, commit e push (autoria genérica; nunca dados pessoais).
7. `vidiq_video_upload` com a URL raw.githubusercontent.com do vídeo, depois `vidiq_social_post_draft_create`: canal UCTjYxAPBsPj93U2xZ_whxrg, público, categoria 15, 19h de São Paulo, descrição + `#shorts #gatos #humor #gateiros`.
   - Ao reler o rascunho, o vidIQ pode mostrar o horário vazio mesmo com ele guardado. Conferir a data na resposta da criação do rascunho e, depois de publicar, no status.

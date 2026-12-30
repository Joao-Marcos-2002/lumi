# Aprendizados

Leia antes de cada vídeo. Uma linha por lição, só o que foi observado. Máximo de 40 lições: junte ou corte as antigas. Lição que se repete vira código ou checagem automática, e sai daqui.

## Economia
- Pedido de voz: 1 por vídeo. O roteiro de 534 caracteres gastou 1 pedido, 1.075 tokens e 12 s (27/12/2026). Correção de uma cena custa mais 1, qualquer que seja o número de cenas mudadas.
- Texto só vai para a voz depois do validador liberado. O programa bloqueia o contrário.
- Emenda: a cena anterior vai junto como contexto e é descartada. Na C8 da barriga o tom ficou a 2% do resto. Escuta do usuário pendente.
- O gasto grande é meu (escrever cena e olhar imagens), não a voz. Comece por `sistema/pecas.py`; escreva só o que falta.
- Uma imagem por rodada: `lume.py olha V`. Depois, só o trecho com dúvida: `olha V 15 18`. Não abra a folha de cada cena.
- Junte todas as correções de uma rodada antes de refazer a prévia (cerca de 90 s para 43 s de vídeo).
- `voz V simular` mostra o gasto antes de pedir.

- `lume.py qualidade V` roda sozinho depois da prévia e do final: só texto. Olhe imagem apenas nos instantes avisados.

- **Ajuste pequeno tem de ser rápido** (o usuário reclamou de 17 min numa correção). O `final` agora compara a prévia nova com a do final anterior e só refaz os quadros que mudaram. Teste: 29 de 93 quadros refeitos, 15 s em vez de 58 s, resultado igual ao do zero.
- Render: a placa de vídeo é o limite. Com 3 processos e 16 amostras, 5 s de vídeo caíram de 110 s para 55 s. De 32 para 16 amostras a diferença média foi 0,15 em 255. Sem raytracing a imagem muda: não desligar.
- Mudou só título, legenda ou som: `montar V`, sem render. Antes de um ajuste, diga ao usuário quanto deve levar.
- Render final do oxímetro: 66 s de vídeo em 15 min do zero (27/12/2026).
- `voz V simular` sai com código 1 mesmo quando está tudo certo: não encadeie com `&&`.
- Folhas em 3 processos paralelos levam cerca de 12 s para as 9 cenas (`videos/2026-12_oximetro/logs/folhas.sh`).
- 169 palavras deram 66 s no oxímetro. Para 45 s, escreva cerca de 115.

## Imagem
- `pedra()` grava a posição na malha: para escalar ou girar no lugar, use `centrar()`. Sem isso, a peça some do quadro.
- No interior do corpo, desligue o sol e a sombra das partículas; o fundo azul-violeta claro evita o aviso de tela vazia.
- Peças novas em `videos/2026-12_oximetro/cenas/cena.py`: `aparelho()`, dedo em corte, `Feixe` (luz que some no caminho), gráfico de pulso, grade de 100.
- Dois objetos comparados: confira se cada rótulo está sobre o seu.
- Anatomia com suavização ao vivo custava cerca de 3,7 s por quadro; gravada na malha, cerca de 0,3 s. `digestivo()` já faz isso.
- Peças do BodyParts3D podem se atravessar e gerar manchas. Apare uma delas com BVH, como em `digestivo()`.
- Sol baixo joga sombra dos personagens uns nos outros. Use sol alto e uma luz de rosto.
- Líquido que nasce como faixa curta parece uma cunha. Faça o nível subir em toda a largura.
- Balão de pensamento: abra o enquadramento (2,6 m) e puxe o centro para o lado do balão.
- Último quadro sem piscada: ele emenda com o primeiro.

- **Tremor (grave, vídeo 1):** a pose do fim da C1 sobrava para as cenas seguintes, e os dois processos do render guardavam poses diferentes. Folhas de quadros espaçados não mostram isso. O motor agora zera a pose a cada quadro, e `qualidade V` detecta.
- Cenas C4 e C5 ficaram com mais de 60% da tela escura e vazia. No próximo corte de tubo, aproxime mais ou dê função ao fundo.

## Roteiro
- **Aberturas dos cinco primeiros vídeos eram lentas:** a pergunta só fechava entre 3,6 e 6,3 s (sorvete e ressonância foram as piores). Agora: tema até 1,5 s, pergunta até 3,0 s.
- Só acelerar 8% não leva a 40 s: os vídeos 3 a 5 cairiam para 49 a 53 s. O resto vem de cortar 20 a 30% do texto.
- Todo vídeo termina com uma pergunta do tema (decisão do usuário, 27/12/2026). "Comenta 'Ronco'" ficou só no vídeo 1: pedir palavra fixa pode contar como isca de engajamento na Meta.
- Começar no meio do problema e fechar com a mesma situação trocada de pessoa agradou ao usuário (vídeo 1).
- Vídeo 2 (oxímetro, 66 s, formato "por dentro da máquina") aprovado pelo usuário sem pedir ajustes.

## Ideias de outras skills, ainda sem prova no nosso canal
Fontes lidas em 27/12/2026, nada instalado: win4r/video-director, Vincentwei1021/anything2explainer, yaxeen/storytelling-skills, sallyrs/video-director, remi-kailli/blender-procedural-animation-skill.
- **Leituras por cena:** liste, em ordem, o que a pessoa precisa entender em cada cena. Uma por vez; a soma decide a duração da cena.
- **Voz e imagem dividem o trabalho:** a voz diz o porquê e a consequência; a imagem mostra a forma e a ordem. Não narre o que já se vê.
- **Explique antes de dar o nome.** Número só entra se virar algo que a pessoa sente ou compara.
- **Uma cor, um significado** no vídeo inteiro.
- **Silêncio curto antes da revelação,** e o som mais forte nela. Som alto entra depois da palavra, nunca em cima.
- **Três estruturas antes de escolher:** a primeira ideia costuma ser o clichê. Não copie a estrutura do vídeo anterior.
- **Movimento pequeno some no celular:** calcule em pixels; 4 px não se vê.
- **Retenção:** compare com o melhor vídeo do canal, ligue cada queda à frase que tocava e reaproveite os picos. Sem gráfico, não há diagnóstico.

## Três vídeos de uma vez (27/12/2026)
- `sistema/kit.py` guarda peças comuns: dedo que enruga, dedo em corte, bonecos, setas, `Mundos`. `sistema/textos.py` e `publica.py` geram todos os textos a partir de um só módulo.
- Sem cota de voz, use `ferramentas/tempos_provisorios.py`: as cenas ficam prontas antes e a voz entra depois. `ferramentas/folhas.sh` mostra várias cenas numa imagem.
- Legenda ocupava y 1380 até o vídeo 5; com `metodo: 2`, y 1200. Em grade ou fila, deixe a última linha acima de 28% da altura abaixo do centro.
- Corte de cabeça: `bisect_plane` no crânio, pele e cérebro (vídeo do sorvete) dá anatomia real em meio segundo.
- `@palavra.` é o fim da palavra; nas referências, tire hífen e reticências (`@uvapassa`, `@um`).
- Não mostre implante sendo puxado pelo ímã: as fontes só sustentam que é preciso avisar.

## Vídeo 6, estalo (primeiro com `metodo: 2`)
- 100 palavras em 6 cenas deram 39,7 s estimados; pergunta fechada aos 2,1 s.
- `Mao` e `Raios` estão em `sistema/kit.py`: mão articulada de costas, dedos que dobram e esticam, riscos de som.
- Título em rosto: deixe os olhos abaixo de y 450; o título nunca sobe além de y 270.
- Rótulo começa na palavra (`@bolha`), não no fim dela (`@bolha.`), senão some antes de ser lido.
- Porcentagem de estudo caso-controle não é "de cada 100 pessoas": confira antes de pôr na tela.


## Voz externa lenta (28/12/2026)
- A voz Will (ElevenLabs) fala a ~140 palavras/min e alonga pausas. `"ritmo": 1.08` e `"pausa_max": 0.45` no episodio.json trouxeram 4 vídeos de 42–68 s para 39–60 s sem gastar créditos.
- Alinhar no máximo 2 vozes ao mesmo tempo: 4 juntas passaram de 3 minutos.
- "réguas discordam" acima de 500 ms: confira pela energia do áudio antes de refazer a voz.

## Produção contínua, vídeos 7 a 14 (28/12/2026)
- **Fala na cena errada:** o alinhador juntava duas pausas à mesma pontuação e jogava o começo de uma frase na cena anterior. Corrigido em `sistema/alinhar.py`. Depois da voz, rode sempre `ferramentas/sobras.py VIDEO`; para refazer só os cortes, `sistema/voz.py ../videos/VIDEO realinhar` (não gasta crédito).
- **Finalizar:** `ferramentas/fecha.sh VIDEO PASTA`, só depois de olhar a prévia e registrar P1, P2 e P3 com o que foi conferido.
- `sistema/lugares.py` guarda sala, cabeça em corte, notas, interrogação, ondas e pés descalços. Olhe lá antes de modelar.
- `grupo(nome, pos, fn)` mantém a posição no mundo: use (0,0,0) e depois `.location.x`. `pedra()` também grava a posição.
- Rosto, balão, sol e interrogação ficam abaixo do título (13% a 21% da altura).
- Confira cada frase com a fonte antes de gerar a voz: "testado em pilotos" era um único voluntário.
- Descarte estudo feito por quem vende o produto (soluço e canudo, 2021: o autor é o inventor).
- No máximo 3 Blender ao todo, contando as folhas de contato.

## Clareza antes da duração (28/12/2026, correção do usuário)
- Frase completa: sujeito, verbo e ligação ("por isso", "quando", "então"). Termo técnico é explicado na hora.
- Para encurtar, tire uma ideia inteira, nunca as palavras que ligam uma ideia à outra.
- Teste antes da voz: leia cada fala sozinha, sem a imagem. Se não der para entender, reescreva.
- 40 s é meta, não teto: use `motivo_duracao` quando a clareza pedir mais.
- **Voz do vídeo 14 em diante:** Will - Deep, Smooth and Affectionate (`CstacWqMhJQlnfLPxRG4`). Os vídeos 7 a 13 ficam com a Will anterior; não refaça áudio pronto só para trocar a voz.
- **Prévias:** `ferramentas/previas.sh video1 video2` faz várias em sequência. Olhe cada folha com os títulos: foi ali que apareceram objetos cobertos pelo título no 14 e no 16.
- Título que termina em `@É`, `@O` ou `@E` pode parar cedo, porque a palavra curta já apareceu antes na frase. Use uma palavra longa e única.
- Penas e pelos: tufos arredondados parecem macios; cones viram espinho.
- Para segurar um vídeo que está na fila: crie `logs/SEGURAR` na pasta dele; apague quando liberar.

## Capas (28/12/2026)
- Padrão novo na seção 6.2.1 do `PROMPT_PRODUCAO.md`, do vídeo 17 em diante. Leia antes de montar a cena 1.
- Nas 15 capas entregues até aqui, o título em uma linha ficava pequeno na grade, e 6 tinham a boca reta (9, 11, 12, 13, 14 e 16). A mais forte é a do bocejo (7): rosto enorme, expressão no auge.
- Teste com o sorvete: em duas linhas, a letra ficou quase duas vezes maior na grade, mas a faixa cobriu as sobrancelhas. Por isso o rosto desce.
- **Capas 2 a 8 refeitas pelo usuário** (28/12/2026), já em `video_XX/capa.png` e em `videos/*/final/`. São a referência visual; as antigas estão em `backups/capas_antigas_2026-12-28`. Rodar `montar`, `final` ou `fecha.sh` nesses vídeos apaga as novas: guarde-as antes.
- O que melhorou: título que diz o assunto sozinho, prova grande ao lado do rosto, câmera mais perto, fundo desfocado, sem legenda, faixa sem cobrir o rosto, traços de movimento no tranco e no estalo.
- Corrigidas a pedido dele: a faixa do 2, 5, 6 e 8 estava alta demais e sumia no corte 3:4; a imagem desceu até a faixa começar em y 270 e o topo foi completado com a cor do fundo. As versões originais dele estão em `backups/capas_usuario_originais_2026-12-28`.
- Título trocado depois: refaça a faixa a partir da imagem sem título. Colar outra por cima deixa borda dupla e foge da fonte Montserrat. A imagem limpa é o primeiro quadro de `final/*_sem_legenda.mp4`; duas linhas ficam melhores juntas (letra 158, passo de 0,81 da letra) do que no espaçamento padrão do `montar.py`.

## Produção em lote, vídeos 17 a 21 (28/12/2026)
- **Peças novas:** `sistema/treino.py` (academia, halter, esteira, medidores, careta), `sistema/cotidiano.py` (quarto à noite, xícara, neurônio, feixe de fibras, espelho, coração, borda escura) e `sistema/lote.py` (textos de um vídeo num arquivo curto).
- **Citação se confere no resumo original antes da voz.** O `validar` só vê se o campo está preenchido: no 19, uma citação tinha um trecho que o resumo não traz.
- Com `Cara(P)`, use sempre `K.faz(nome, t)`. `P.expressao` sozinho deixa os olhos apertados por cima dos abertos.
- Boca reta na capa enfraquece o rosto: use susto, careta ou boca triste.
- `leg_y` na cena move só a legenda daquela cena: 1400 na capa com rosto baixo, 1500 quando há contagem no meio da tela.
- Número por extenso com pausa antes ("de... vinte e quatro") começa mais tarde do que o alinhador diz: confira o silêncio e some a diferença ao título.
- Sorteio com o mesmo índice para lado e destino (`i % 2` e `i % 6`) joga tudo para um lado só: sorteie o lado à parte.
- Tremor do rosto pode acusar "clarao" num quadro só. Olhe os vizinhos antes de refazer.

## Velocidade sem perder qualidade (28/12/2026)
- **Só o que mudou na imagem é renderizado.** `sistema/impressao.py` resume tudo o que aparece em cada quadro (malhas, posições, materiais, luzes, câmera, ajustes). Resumo igual: o quadro pronto é reaproveitado; diferente ou desconhecido: renderiza. Vale para prévia e final, mesmo quando muda uma peça comum.
- Prova: mudando peças de duas cenas do vídeo 21, as outras cinco foram reaproveitadas, e os 691 quadros comparados com um render do zero diferiram no máximo 1 em 255 (o mesmo que renderizar duas vezes). Legendas e som idênticos em 12 vídeos.
- Isso fechou uma falha: antes, mudar `cotidiano.py`, `treino.py` ou `kit.py` não invalidava quadros velhos. `sistema/reuso.py` deixou de ser usado.
- **`lume.py checa V1 V2 V3` antes de toda prévia** (~10 s por vídeo, sem render): acusa faixa ou legenda sobre peça pequena e cena que começa vazia. Testada com 7 defeitos reais: pegou 6. É por caixas, então dá alguns alarmes falsos (vapor, bolinhas) e não substitui olhar a prévia.
- Ela achou no 21, já entregue, um raio escondido pela faixa: olhe também os ícones pequenos na folha da prévia.
- Quem limita é a placa de vídeo: 13 a 17 min por final com 3 Blenders e 5,3 de 6 GB. Mais processos não ajudam. Renderize um lote enquanto escreve o próximo.
- `du` nas pastas de quadros demora minutos; não use.

## Lote 22 a 26 (28/12/2026)
- **Peças novas em `sistema/objetos.py`:** celular, livro, despertador, relógio que pinta minutos, óculos, fone grande, ondas de som, olho enorme com pálpebra que pisca, células do ouvido com pelos, `fundo_liso()` para a capa e `senta()`.
- **Peça que muda de tamanho nasce na origem.** `pedra(nome, (x, y, z), ...)` grava a posição na malha: ao mudar a escala ou girar, a peça sai do lugar. Crie em (0, 0, 0) e use `o.location`. Foi assim que os pontos fugiram do cérebro e os sinos do despertador ficaram tortos.
- **A mesma personagem em dois lugares do `Mundos` some.** O último lugar cadastrado a esconde. Cadastre só o cenário e mostre `P.raiz` por fora (ver a cena do vídeo 26).
- Boca `o` aumentada parece focinho; para bocejo ou moleza, use `aberta`.
- Objeto escuro sobre fundo escuro não se lê na capa: o halter só apareceu quando ficou coral.
- Contagem parada por mais de 2 s cansa: faça os blocos encherem durante a frase inteira.
- Ícone sobre medidor: some a altura do ícone à do tubo e deixe tudo abaixo de `c + 0,28h`; a base do tubo fica acima da legenda.
- Conferidor de citações: compare cada `trecho_que_sustenta` com o texto lido antes da voz. Nesta leva, pegou duas citações emendadas.

## Vídeo 23, O Caso do Ronco: primeiro em 2D (28/12/2026)

- **Como funciona:** o vídeo que tem `cenas/cena.js` é desenhado em 2D (`sistema/desenho2d.js` e `sistema/render2d.mjs`); os outros seguem no Blender. Os comandos do `lume.py` são os mesmos.
- **Tempo:** prévia em 11 s e final completo em cerca de 90 s. Os finais em 3D levam de 9 a 17 min.
- **Sons próprios:** arquivos em `audio/sons/*.wav` viram efeitos daquele vídeo; `trilha.wav` troca a música. `"frase": true` na cena usa legenda por frase, sem salto.
- **Tremor:** no máximo uns 6 por segundo. Mais rápido que isso, a tela pisca.
- **Duração:** 106 palavras com gritos entre as frases deram 46 s. Para 40 s, usar até 85 palavras.
- **Ainda não sabemos** se o público prefere 2D: comparar com os vídeos 1 e 8 na mesma idade, com pelo menos 300 visualizações em cada um.

## Vídeo 24, O Dedo que Envelheceu: personagem 2D em cenário 3D (28/12/2026)

- **Como ligar:** a primeira linha de `cenas/cena.js` contém a palavra `palco`. Sem ela, o vídeo segue em 2D plano, como o 23.
- **Tempo medido:** prévia de 41 s em cerca de 30 s; folha de 14 quadros pequenos em cerca de 8 s; final completo, com montagem, capa e conferência, em cerca de 4 min (quadros: 110 s).
- **Folha antes da prévia:** ver 12 a 18 quadros pequenos pega quase todos os defeitos de enquadramento. Corrigir todos numa passada só.
- **Enquadramento vertical:** metade da largura visível = distância × tan(campo/2) × 0,5625. Fazer a conta antes; os erros mais comuns foram personagem cortado do lado e objeto na frente do rosto.
- **Personagem que corre:** a câmera acompanha o x dele.
- **Depois de queda ou mergulho,** alguém precisa voltar à cena, senão sobra fundo vazio.
- **Cena escura:** subir a exposição para 1,25 a 1,4 e reduzir a vinheta. Luz de abajur forte demais deixa o rosto manchado.
- **Legenda em y 1450** ficou abaixo da boca nos closes. Etiquetas ficam acima de y 1215.
- **Piscada:** o olho fechado precisa de linha curva; só a pele tapando parece defeito.
- **Som sobre palavra:** colocar o efeito depois da palavra ou baixar para cerca de 0,5.
- **Duração:** 90 palavras com pausas deram 41 s. Usar até 80.
- **Abertura refeita depois do retorno:** a primeira versão só cortava aos 5,1 s e deixava o dedo liso por 2,5 s. A nova começa envelhecendo, corta em 0,8 s e 1,6 s e usa um contador. Reaproveitou a mesma voz. A anterior está em `final/abertura_1`.
- **Título desenhado na cena** (contador, placa): declare `titulo_na_cena` no `episodio.json` com o texto exato usado em `cena.js`. Sem isso, o validador bloqueia por falta de título no quadro 0.

## Vídeos 25 a 27: histórias com personagens novos (28/12/2026)

- **Tempo medido:** prévia de 40 s em 41 a 53 s; folha de 40 quadros soltos em cerca de 1 min; capa em 1 a 3 s.
- **Enquadramento sai apertado na primeira tentativa.** Largura visível com campo 36 = 0,365 x distância. Letreiro de 4,5 unidades pede 12,9 de distância. Ajuste geral: variável `LONGE`, de 1,12 a 1,32.
- **Luz de foco:** entre 30 e 80 com exposição de 1,1 a 1,5. Acima de 150, a tela fica branca.
- **Boca `aberta` não existia** em `boneco.js` e sumia sem aviso. Foi criada, e nome desconhecido agora vira boca reta.
- **O chão corta o personagem** que fica abaixo de y 0. Na capa, suba a câmera em vez de descer o boneco.
- **Gravata e mão cobrem a boca** no rosto grande da capa. Tirar o acessório.
- **Personagem amarelo com tufos virou girassol.** O nervo ficou lilás.
- **Grade na frente do rosto:** alinhar o vão entre as barras com os olhos.
- **Aviso "réguas discordam":** nos dois casos conferidos com ajuste, a palavra seguinte estava marcada de 0,2 a 0,3 s tarde. Medir as pausas pela energia do áudio e corrigir `tempos.json`.
- **Primeira palavra:** 10 das 24 cenas saíram baixas. `primeira.py` corrige e guarda a voz original em `audio/voz_original`.
- **Fontes:** o texto completo pelo Europe PMC deu erro 500; o `efetch` do NCBI com `db=pmc` funcionou.
- **JavaScript:** `-x**2` é erro; escrever `-(x**2)`.
- O `python` do sistema não existe. Usar o do projeto ou o Node.
- **Defeito anotado, sem refazer:** no 27, a legenda "sensíveis" passa sobre a boca do nervo no close; no 25, a legenda encosta na etiqueta TELA. Nos próximos closes, deixar a boca acima de y 1380.

## Vídeo 28: história com lógica (28/12/2026)

- **Revisão que funcionou:** para cada objeto da história, perguntar "onde ele apareceu antes?". A câmera do flagrante surgia do nada; agora está sobre a porta desde o primeiro quadro.
- **Pensamento precisa de dono:** o balão do espelho agora sai de um raio da fila.
- **Pergunta final com consequência na tela:** na "porta sozinha", os raios entram.
- **Virada com pausa:** `pausas={"flagrou:":.35}` separou bem a frase que muda a história. Medido na voz: silêncio de quase 0,6 s antes de "ele engole".
- **Alvo na boca:** o rosto de quem voa fica cerca de 1 unidade acima da origem dele, vezes a escala. Descontar isso para o personagem não entrar pelo olho.
- **Tempo:** alinhar uma voz leva cerca de 100 s, duas por vez. A prévia de 36,6 s levou 38 s.

### Vídeo 28, versão 2 (28/12/2026)

- **Mistério e resposta em cenas diferentes:** os raios somem na cena 2 sem explicação, e a cena 6 mostra por quê. A imagem planta a pergunta que a fala responde depois.
- **Ligação entre cenas pela mesma pessoa:** o raio que sobra na cena 2 é quem observa de fora na cena 3.
- **Dado de estudo na tela:** o medidor mostra ABSORVE alto e REFLETE quase zero, sem número, porque a fala diz "principalmente".
- **Letreiro da cena e etiqueta:** nos closes, esconder o letreiro que fica atrás da etiqueta.
- **Neon que pisca:** apagado por 0,2 s não conta como clarão; por 0,06 s, conta.
- **Nome já usado no motor** (`entra`) só dá erro ao desenhar, não no `node --check`.
- **Segunda voz do mesmo vídeo:** renomear o mp3 antigo antes, senão o gerador se recusa. A versão 1 inteira está em `versao_1/`, na pasta do vídeo.

### Vídeo 29, a gota de férias (28/12/2026)

- **94 palavras deram 45,6 s:** cerca de 2,4 s vêm do silêncio para a segunda gota e 1,2 s do respiro na pele. Para ficar em 40 s com esse final, mirar 80 palavras.
- **Palavra repetida sem gastar crédito:** o "férias!" do fim é recorte da cena 4 (`faz_sons.py`, efeito `ferias2`). Só funciona se houver silêncio dos dois lados; medir antes.
- **Piada que se repete:** gesto igual, personagem diferente. Duas gotas idênticas pareceram a mesma; funcionou com cor, mala, voz mais aguda, placa PRÓXIMA! e a primeira na tela.
- **"É que" depois de um desejo** parece explicar o desejo. Dizer o que está sendo explicado: "A expulsão tinha motivo".
- **Nervo chega à glândula por dentro**, nunca pela superfície da pele.
- **Placa importante fica acima do meio da tela:** embaixo, a legenda (y 1450) passa por cima.
- **Mão perto demais do ombro** faz o braço dobrar para fora do quadro: reduzir `braco` (90 a 120) nessa pose.
- **Tranco na voz gerada:** no "esperando o ônibus" havia 75 e 95 ms mudos sem vírgula. `audio/conserta_voz.py` emenda com cruzamento de 12 ms e corrige os tempos. Silêncio curto antes de p, t, c e q é normal; suspeitar dos outros.

### Vídeo 30, a placa inquilina (28/12/2026)

- **Pausa longa no meio da frase:** `sistema/trancos.py PASTA` lista; `sistema/emenda_voz.py PASTA C1@1.01 ...` encurta para 0,12 s sem nova geração. Rodar depois de `voz` e de `primeira.py corrigir`, antes dos sons.
- **92 palavras deram 41,9 s** com um respiro só.
- **Pronome entre duas personagens femininas** ("dela") pode apontar para a errada. Repetir o nome.
- **Conclusão de estudo que chama o próximo personagem** evita que ele apareça do nada: "Bochechar não basta: é preciso esfregar".
- **Final de férias tem consequência na imagem:** com o dente limpo, o fio de férias pareceria dispensável; a placa voltando resolve e emenda com o começo.
- **Nome repetido no motor** (`MF`): juntar os seis arquivos do sistema com a cena e passar `node --check` acha todos antes da prévia.
- **Erro `webSocketDebuggerUrl`** na prévia: o navegador de desenho não abriu a tempo. Rodar de novo; aproveita os quadros prontos.
- **Versão 3:** a mesma voz, em nova geração, saiu uns 5% mais lenta; 104 palavras deram 51,4 s, não os 48 s previstos. Estimar com 10% de folga. O ritmo tem teto no programa: não acelerar além dele.
- **Estado que vaza entre planos:** objeto movido num plano fica fora do lugar em outro, porque o render é dividido. Repor a posição na função do lugar.
- **Largura visível:** com `fov` 36, cabem cerca de 0,37 da distância. Dois personagens e uma porta pedem distância 14.
- **Plaquinha na mão** precisa de `braco` 88 e câmera com folga do lado dela.

## Vídeo 31 (foto do sangue)

- **Intruso preparado:** quem vai invadir a cena já espia na janela desde a primeira. A invasão surpreende sem parecer aleatória.
- **Palavra espremida na marcação** ("como", "glicose" com 0,01 s): comparar com o volume da voz e corrigir `tempos.json` à mão, sem nova geração, antes de emendar.
- **90 palavras deram 43,5 s**, com cinco emendas.
- **Close entre dois objetos iguais** corta o vizinho e a placa dele: esconder o vizinho naquele plano.
- **Vidro de cena:** opacidade 0,07 basta; com 0,2 o personagem atrás fica lavado.

## Vídeo 32 (Doze e Oito)

- **Corte entre cenas na pausa errada:** começo de cena com palavras de 0,01 a 0,09 s e "silêncio dentro" da última palavra da cena anterior são o mesmo defeito: o começo da fala ficou preso na cena de trás. `audio/conserta_corte.py` do vídeo devolve o trecho à cena certa, da mesma gravação, e realinha. Conferir isso antes de `primeira.py`.
- **100 palavras deram 39,6 s** depois das emendas.
- **"Nunca se encontram" vale na imagem:** nas trocas de porta, um some antes de o outro surgir.
- **Bandeja na mão** precisa de `braco` 92; com o braço normal, o cotovelo dobra até o chão.
- **Quem sai por trás de outro personagem** precisa subir em arco para ser visto.
- **Voz inteira sem emenda:** `audio/voz_inteira.py` do vídeo 32 corta uma gravação única só nas pausas, sem mudar volume nem encurtar silêncio. Preferir a juntar gravações.
- **Trava esquecida:** `renders/.trava` pode ser de um processo já encerrado. Antes de esperar, conferir se o número em `.trava/pid` ainda está ativo. A prévia não pode ter limite curto de tempo.
- **Refazer só metade da voz (o dono ouviu defeitos; evitar):** `audio/voz_parte2.py` do vídeo 32 pede só as cenas novas, com o texto anterior como contexto, iguala o volume e junta com as cenas prontas. 267 caracteres em vez de 500.
- **`gente` não está no motor:** o corpo vive em `cenas/cena.js` do vídeo 30; copiar as linhas. De costas, precisa de cabelo por cima do rosto.
- **Erro `quadro is not defined`** quer dizer que a cena parou antes do fim por outro erro, em geral um corpo inexistente. A folha mostrada é a antiga.


## Vídeo 33 (descanso entre séries)

- **82 palavras deram 42,5 s:** a voz saiu a 139 palavras por minuto, bem mais lenta que no 32. Para ficar em 40 s, mirar 75.
- **PubMed bloqueia o leitor de páginas:** a API oficial (`eutils.ncbi.nlm.nih.gov`, `efetch`, `db=pubmed`) entrega o resumo.
- **Teste pequeno, imagem pequena:** a diferença do estudo aparece na mesma proporção (7 contra 8), sem exagero.
- **Texto que muda na cena** (painel) precisa ser definido em todo plano onde aparece; senão sobra o do plano anterior.
- **Halter na mão erguida cobre o rosto:** afastar a mão uns 90 de lado e usar `braco` 230.
- **Flecha vista de frente parece mira:** girar para mostrar o corpo dela.
- **Erro `webSocketDebuggerUrl`** apareceu duas vezes: repetir a prévia aproveita os quadros prontos.

## Produção contínua, vídeo 34 em diante (29/12/2026)

- Referência de som não aceita hífen: `@caminhão-pipa.` falha; escrever `@caminhãopipa.`.
- `lume.py voz` pode cortar no lugar errado: no 35, "estofado" foi parar no começo da cena seguinte. Conferir com `ilhas.py` se a última palavra de cada cena não ficou espremida em menos de 0,2 s; `recorta.py` devolve o trecho.
- Personagem de corpo largo perto do centro põe a boca atrás da legenda (y 75% da tela). Baixar a câmera uns 0,4 deixa a boca acima dela.
- Luz que pisca vira contradição num quadro parado: enquanto a fala diz "continua", manter aceso e variar só o brilho.
- Se a folha falhar com "webSocketDebuggerUrl" ou "Chrome nao abriu": era porta velha numa pasta temporária de mesmo número. O `render2d.mjs` agora usa perfil novo e tenta três vezes.
- Verbo de tamanho precisa de mudança de tamanho: "diminui" só com a luz caindo não foi entendido (36).
- O `recorta.py` pode rodar em vários pares de cenas do mesmo vídeo; rodar antes de `emenda_voz.py` e `fixa.py`.

## Lote 39 a 55 (29/12/2026)

- **Altura da legenda no mundo 3D:** com `fov` 36, ela cai perto de `para.y − 0,166 × distância`. Rosto, número e etiqueta ficam acima disso; ou a câmera desce até a legenda cair abaixo dos rostos.
- **Cada plano define tudo o que mostra:** posição, escala, visibilidade e texto. O render é dividido, e o que sobrou de outro plano aparece. Material criado com cor em texto é compartilhado: mudar um muda todos.
- **Ação narrada precisa aparecer no meio dela:** dizer que o disco cai pede o disco caindo e depois no chão. Foi a queixa mais comum dos leitores.
- **Nome escrito no personagem** (crachá, faixa) resolve quase toda dúvida de "quem é esse".
- **Nome repetido dentro da mesma cena** (duas `const KG`) faz o `junta` trocar os dois sem fim. Conferir antes de criar.
- **O P3 exige prévia feita com a cena e a voz atuais.** Qualquer ajuste depois dela pede outra prévia.
- **Pico da voz:** `logs/teto_pico.txt` (padrão −1,5) baixa o teto de um vídeo só, quando o final acusa pico.
- **`passo()` antes da pose dos braços;** depois, ele apaga a pose. Para espelhar um personagem, `scale.x *= -1` após a pose.

## Lote 56 a 65 (29/12/2026)

- **Mostrar o exercício, não a placa.** Quando a fala dá um exemplo de exercício, o personagem executa aquele movimento embaixo da placa. Agachamento fica claro de perfil, com joelho e quadril calculados (`PERF`, vídeo 63).
- **Gráfico diz o que mede.** Sem número na fonte, a placa avisa "sem escala". Com número, a contagem termina junto com a palavra falada.
- **Dois frascos precisam de formas diferentes,** não só de rótulos diferentes: o espectador confundiu soro com spray.
- **Nome do personagem na testa,** e não no peito: a legenda passa em 75% da altura e cobre o peito.
- **Nome de efeito no texto precisa existir na fala com a pontuação certa** (`@andar.`), senão a prévia para com "palavra ausente".
- **Parâmetro `gira` já é usado pelo motor** e roda o boneco inteiro. Para rodas, usar outro nome.

## Lote 66 a 85 (29/12/2026)

- **Legenda e câmera:** a legenda fica em 75% da altura. Para subir bases de gráfico e nomes, baixar o alvo da câmera (`para.y`, em geral 2,4 a 2,7). Para passar o nome por baixo dela, subir o alvo.
- **Barra que ainda vai crescer** parece resultado zero ou empate. Começar já visível e terminar junto com a palavra do número.
- **Mesmo grupo, mesmo rótulo** nos dois gráficos do vídeo. "OS DOIS" confundiu; "+ ÁLCOOL" e "SÓ ÁLCOOL" resolveram.
- **Fala curta de negação** ("uma hora antes, não") pede placa que diga o efeito: PODE.
- **Nomes que o motor já usa** quebram a cena: `bt`, `cam`, `MD`. Usar `bat_`, `cmr`, `MEDS`.
- **Erro de cena:** `render2d.mjs` agora mostra o erro real ("falha ao abrir a cena: ...").
- **P3 cai se a cena ou o motor mudarem depois da prévia.** Mexer no motor obriga a refazer a prévia de todos os que ainda não têm final. Aconteceu com o 71 e o 75.
- **A fila pode terminar com código 0 mesmo se a final falhar.** Só está entregue quando `logs/fecha.log` diz "saida 0, OKs: 10" e "entregue em".
- **Trazer o estudo para a história (73, 81, 83, 85, refeitos a pedido do dono):** dar ao lugar dois ou três cômodos de cor e forma diferentes e fazer a ação neles. O número vira objeto na mesma proporção: 20 e 14 moedas, 14 e 9 marcas de fita, 11 e 5 carimbos no cartão de ponto. O plano médio do 73 caiu de 6,7 para 2,5 s com a mesma voz.
- **O `piso.py` só enxerga corte com mudança grande de cor.** Trocar a ação na mesma parede não conta. Cômodos diferentes resolvem na imagem e na medida.
- **Pilha ou barra sobre balcão:** alvo da câmera em 2,3 a 2,5, para o nome na frente do balcão ficar acima da legenda.

## Lote 86 a 91 (29/12/2026)

- **Encurtar vídeo já narrado sem gastar crédito:** cada cena é um trecho entre silêncios. Recortar a cena inteira do MP3 pago, apontar `roteiro/voz_externa.txt` para o novo WAV, renumerar e rodar `lume.py voz`. O 86 caiu de 46,5 para 38,3 s com zero crédito.
- **Tremor rápido pisca na final:** `Math.sin(T*61)` com 30 quadros por segundo alterna quadro sim, quadro não, e a final reprova. Usar de `T*28` a `T*36` e amplitude pequena. A prévia não acusa.
- **Cama vista de cima:** montar o quarto como parede (`R` a 60 de altura, para o chão do motor não aparecer). A pessoa fica de frente para a câmera e a cama inteira pode girar.
- **Material igual é compartilhado:** duas peças com a mesma cor e opacidade usam o mesmo material. Para mudar a cor ou a transparência de uma só, `m.material=m.material.clone()`.
- **Bola branca não vira vapor.** Usar traço ondulado na sobreposição (`fumo`, vídeo 88).
- **Tirar a pergunta final de áudio pago:** `ferramentas/tira_pergunta.py VIDEO`, antes de mudar o texto. Corta no silêncio e aponta `voz_externa.txt` para o novo WAV. Usado no 89, 90 e 91, sem crédito.
- **Personagens novos em `fonte.js`:** mosquito crítico (89, `FIG.mosca`), nariz vermelho com lenço (90, `resf`, `lenco`, `inf`; `boca:'nada'` esconde a boca), rosto em corte com seios da face (90, `corteF`).
- **`piso.py` acusa registro curto:** cada parte de `logs/espectador.md` precisa de pelo menos 80 letras. Conferir a saída dele direto, porque um filtro na saída da prova pode esconder o aviso.

## Especial "Essa rep contou?" (29/12/2026, desafio de pausa; espera a avaliação do dono)

- **Uma fonte só para o julgamento:** régua, painel, selo, festa e corpo saem de `fase(f)` em `videos/2026-12_essa_rep_contou/cenas/cena.js`. Dificuldade: `F_OK` e `F_TOQUE` (sucesso em 10 quadros, 0,33 s); o som usa os mesmos números em `audio/faz_sons.py`.
- **Protagonista em 2D detalhado:** `rosto()` nessa cena parte de `lume()` (capa 23), com expressões `forca`, `susto` e `vence`. Também há `corpo()` com músculo ligável, `pessoa()` com seis figurantes, `maoAberta()` e `punho()`.
- **Mão perto não pode parecer mão encostada:** deixar vão visível entre dedos e barra antes do toque.
- **Refazer só os quadros mudados:** modo `folha` com `LARG=1080` nos instantes certos e cópia para `renders/quadros`.
- **Peças do 91 novo (`2026-12_celular_no_vaso/cenas/fonte.js`):** banheiro com meia parede (a pessoa sentada aparece só do peito para cima), corredor com porta que abre, cadeira de praia, guarda-sol, relógio com ponteiros (`relo`), avó de coque e óculos (`vo:1`), quadro de cem pessoas (`cem`).
- **`lume.py` não tem ajuda:** `novo --help` cria uma pasta chamada "--help". Ler o `CLAUDE.md` do projeto.
- **Comparação na tela:** o segundo grupo acende na primeira palavra dele ("Sem"), não no número; senão parece zero.

### Versão 2 (29/12/2026, refeita do zero; espera a avaliação do dono)

- **O que o dono reprovou na v1:** personagem errada, vista de frente que não lia como supino, tela poluída, braços compridos e moles, sucesso fraco, tempo morto depois do sucesso. A narração também saiu.
- **"A menina da capa" pode não estar nas capas da pasta de entrega.** Ela é a atleta do vídeo 41 (`FIG.atleta`: pele `#F0B48A`, cabelo `#7A2E14`, faixa branca, camiseta `#E8402F`). Referência ambígua de personagem: procurar também nas cenas e mostrar um quadro antes de produzir.
- **Corpo real em 2D:** `cenas/nova.js` projeta metros na tela (`pj`) e calcula cotovelo e ombro com ossos de tamanho fixo (`ik`). O membro não estica. Serve para qualquer exercício.
- **Vista lateral do lado da cabeça:** a anilha de perto cai sobre o quadril, e não sobre o rosto; a barra fica reta na tela e casa com a linha.
- **Placar e barra saem da mesma função** (`falta(t)`), que também comanda o tom de tensão do som (`audio/falta.json`).
- **Emenda do som em loop:** tom contínuo precisa fechar um número inteiro de ciclos, senão estala.

## Inserir um trecho em vídeo pronto (88 v2, 29/12/2026)

Copiar o projeto para `_v2` e acrescentar uma cena (`C5B`) no `episodio.json`. A voz sai de um pedido só do trecho (`audio/voz_trecho.py`), com as falas vizinhas como contexto, e entra no cache que o `voz.py` emenda. As cenas seguintes rodam no relógio original (`logs/une.py`: T menos a duração do trecho) e saem iguais às antigas. O pedido tinha 126 caracteres, mas o saldo caiu 238 créditos (188 logo depois, 238 no fim da sessão). Causa não confirmada; talvez o contexto conte. Prever o dobro.

## Vídeo 93, cinco truques para o calor (29/12/2026)

- **Lista sem cara de lista:** cada truque deixa o objeto que o próximo usa (toldo, raspadinha, bacia, camiseta), e a última dica causa a piada. A palavra da piada (VENTILADOR) e o motivo da visita (bilhete na geladeira) aparecem antes.
- **A voz do Will sai mais lenta com muitas frases curtas:** 77 palavras deram 38 s. Para voltar a 32 s sem gastar crédito: uma frase da abertura virou letreiro, `ritmo` 1.1, `pausa_max` .14 e `emenda_voz.py` nos silêncios acima de 120 ms.
- **O desenho também dá o conselho:** a fala dizia "água fresca" e a bacia tinha gelo. O espectador cego disse que copiaria a imagem.
- **Letreiro grande precisa de cerca de 1 s:** ao cortar uma frase, conferir quanto tempo o letreiro dela ficou na tela (tinha sobrado 0,35 s).
- **Peças em `2026-12_ventilador_do_vo/cenas/fonte.js`:** geladeira aberta e vista por trás, toldo que desce, carrinho de raspadinha, `raspa` (raspadinha na mão), barriga em corte com gelo derretendo, mãos com vasos, bacia que vira, quarto de hospital com monitor (`ecg`), avô com bigode (`vovo`) e máscara (`masc`).

## Vídeo 94, peso de frango e creatina (29/12/2026)

- **Olhar o número da pasta antes de entregar:** `ls -d video_9*` e a pauta. O 92 já estava reservado para o "suco", que ainda não foi produzido.
- **Fim de palavra cortado na divisa de cena:** a sobra de "musculação" caiu no começo da C4. `recorta.py` corrige sem gerar voz de novo. O `ilhas.py` recebe a pasta do vídeo, não o nome.
- **87 palavras deram 42,8 s;** com `emenda_voz.py` (alvo 0,13) e caudas menores, 38,6 s, sem gastar crédito.
- **Braço que estoura:** acontece quando a mão chega perto demais do ombro. Afastar a trajetória da mão.
- **Etiqueta presa ao halter desce com a mão e bate na legenda.** Conferir o ponto mais baixo do movimento, não só o quadro parado.
- **Peças em `2026-12_peso_de_frango/cenas/fonte.js`:** frango com halter de 1 kg, halteres com etiqueta, pote e colher de creatina, balança com visor, calendário "todo dia" e barra do levantamento final.

## Vídeo 92, o suco no espelho (29/12/2026)

- **Mudança contínua no corpo:** um só número `k` (0 a 1) controla cabelo, acne, pele, músculo e camiseta em `moco(o)`. Cada cena recebe uma faixa de `k`; o 1 fica só no último quadro.
- **Falha de cabelo:** traços largos cor de pele parecem dedos. Usar muitos fios finos, com cor entre o cabelo e a pele.
- **Braço que penteia:** cotovelo na altura da orelha e por fora da cabeça; com o cotovelo baixo o braço cobre o rosto.
- **Bolinhas com brilho próprio dentro do vaso estouram a imagem:** `emissiveIntensity` perto de .3 e esconder o que fica a menos de 1,3 unidade da câmera.
- **Número que desce:** deixar o "ANTES" na tela desde o começo da contagem; sem ele, o valor do meio parece um dado solto.
- **`em("@Mas")` acha o primeiro "mas";** o segundo é `"@Mas#2"`.
- **Peças em `2026-12_suco_no_espelho/cenas/fonte.js`:** homem que muda, pia com pente e fios, fibras em corte, receptor, vaso por dentro com câmera em viagem, cérebro com hipófise, túneis do testículo com cem luzes, tela dividida entre dois palcos 3D.

## Sistemas energéticos v3, refeito a partir de um teste externo (29/12/2026; aprovado: "excelente")

- **Arquivos:** `referencias/sistemas_energeticos/` (`cena.js`, `sons.py`, `render.mjs`, `monta.sh`). Fora do `lume.py`: sem portões, sem gerar voz. A narração Ludo foi reaproveitada com `atempo=1.08`; o relógio da cena segue a narração original e o render divide por 1,08.
- **Ideia que amarrou a explicação:** um único sprint de 30 s. O cronômetro e uma janela redonda com a corredora continuam na tela enquanto a câmera está dentro do músculo; a bateria de fosfocreatina volta na resposta e no convite.
- **Peça nova: `atleta(p)`, pessoa de perfil com quadril, joelho, cotovelo e rabo de cavalo articulados.** Modos `corre` (cansaço de 0 a 1), `terra` (levantamento terra) e `livre` (pés, mãos e quadril por ponto; serve para largada, queda e deitada). Também desenha direto na tela, sem palco.
- **Já como peça comum:** a atleta, o cronômetro, a bateria, a janela e as moléculas estão em `ferramentas/pecas_perfil.js`, opcional em `junta_cine.sh VIDEO pecas_perfil`.
- **Só na cena deste vídeo:** estádio com fundo que se repete (`anda`), filamentos que puxam, ADP/ATP e creatina com fosfato que troca de lugar, glicose que quebra em duas, mitocôndria em corte, telão com curvas.
- **Render em 5 processos com a placa de vídeo:** 1376 quadros em 1080 x 1920 em cerca de 70 s. O script do teste usava `swiftshader` (processador).
- **Curvas e bateria são esquema, sem escala;** o vídeo não diz porcentagem porque a narração não traz fonte numérica.

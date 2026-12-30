# Direção para os próximos vídeos

Pedido do dono em 29/12/2026. Vale para todo vídeo ainda sem final. Os já finalizados não são refeitos. Complementa o `METODO_LUME.md`; as travas obrigatórias estão na seção 3.9 dele.

**Ideia central:** a história continua acontecendo durante a explicação. O dado entra no lugar da história, na mão dos personagens dela.

## 1. O que foi conferido

Base: roteiros, medições de `logs/p_piso.log` e um quadro a cada 2 s dos vídeos 24, 29, 45, 55, 60, 65 e 70; um quadro a cada 2,5 s das prévias 71 a 85. Som, voz e movimento contínuo não foram avaliados. Não há métricas de público em `metricas/`: tudo aqui é avaliação visual e editorial, não prova de retenção.

**Quadros em que os personagens e o lugar da história somem** (contagem a olho, aproximada):

| Vídeo | Fora da história | O que aparece no lugar |
|---|---|---|
| 24 | 0 de 20 | O corte do dedo por dentro ainda é o próprio dedo |
| 29 | 1 de 23 | Glândula |
| 45 | 9 de 29 | Sala azul com atletas e barras; os irmãos somem |
| 55 | 13 de 30 | Sala vermelha com barras, ampulheta e outra pessoa |
| 60 | 4 de 28 | O sábado continua, mas vira apoio para placas de instrução |
| 65 | 21 de 31 | Sala roxa e verde; o alpinista some do estudo até o topo |
| 70 | 18 de 29 | Sala laranja; a previsão do tempo só volta em dois momentos |

**A avaliação do dono se confirma, com dois ajustes:**
- O 29 é o mais próximo do 24. As placas dele quase sempre estão na história (SAÍDA, SÓ IDA).
- O 24 também usa bastante texto (contador, jornal, testamento). A diferença é que cada texto é um **objeto da história ou uma piada**. O problema não é ter placa, é a placa solta que repete a fala.

**O que a avaliação ainda não tinha visto:**

| Vídeos | Plano médio (média dos vídeos) | Palavras |
|---|---|---|
| 24, 30 e 33 (aprovados) | 2,1 a 2,4 s | 82 a 104 |
| 34 a 55 | 2,3 s | 102 a 149 |
| 56 a 70 | 3,4 s | 120 a 140 |
| 71 a 85 (prévias) | 4,6 s | 129 a 154 |

- O `piso.py` já acusava isso, mas ele só avisa, e os vídeos seguiram. O medidor pode não ver cortes entre fundos iguais; nesse caso o número alto mostra que o fundo não mudou, que é o mesmo defeito.
- Todos os 15 roteiros de 71 a 85 passam de 40 s com um motivo de uma linha ("Cortar tiraria..."). A exceção virou padrão.
- Os vídeos 45 a 85 repetem a mesma sala de parede listrada e piso de tábua, só mudando a cor, com etiqueta no topo e duas barras sobre blocos pretos.

## 2. Antes de animar

Escrever em `storyboard/`, em poucas linhas:

1. **Quadro 0:** qual ação mostra o problema sem som?
2. **Fio:** personagem, objeto ou consequência que vai do começo ao fim.
3. **Lugar do estudo:** em que parte do mundo da história o teste acontece, e quem mostra o resultado?
4. **Objeto que volta:** onde aparece, onde é usado, que sentido novo ganha no final.
5. **Escalas:** pelo menos um detalhe, um plano aberto, uma mudança de espaço e, se couber, uma entrada no mecanismo.

## 3. Regras de cena

- **Estudo não abre sala nova.** Os participantes entram no lugar da história.
- **Número vira diferença física:** altura, distância, quantidade, na mesma proporção da fonte. O número continua grande na tela (seção 3.5 do método). Barra só quando nada da história puder mostrar a proporção.
- **Teste da placa:** tirar o texto. Se a cena ainda se entende, a placa sai. Se não, tentar primeiro uma ação. Ficam número, unidade, nome que o público não conhece, ressalva e piada escrita num objeto.
- **Um foco por plano.** Com a legenda na tela, no máximo mais um texto que precise ser lido.
- **Instrução de treino é ação do personagem da história,** no lugar da história, não de um boneco neutro em sala vazia.
- **Fundo:** não usar a sala listrada como lugar principal. Cada lugar tem uma forma própria, reconhecível sem a cor.
- **Objeto claro não justifica ciência torta.** Se a metáfora distorcer o resultado, a ciência ganha e o gráfico fica.

## 4. Duração

**Regra nova do dono (29/12/2026), vale mais que o resto desta seção:** diminuir bastante. Mirar 30 a 35 s, teto de 40 s sem exceção, 70 a 80 palavras com o convite final e nunca mais de 90. Detalhes na seção 3.9 do `METODO_LUME.md`.

Não há conflito de fato: o aviso no topo do `PROMPT_PRODUCAO.md` diz que o método vence. Vale **mirar 75 palavras**.

- Passou de 75: apontar qual ligação lógica pediu isso.
- Passou de 40 s (seção 3.9 do método): `motivo_duracao` diz o que já foi cortado e o que se perderia. "Cortar tiraria o passo a passo" não basta.
- Primeiro candidato a corte: segundo estudo, segunda instrução ou ressalva que não muda a decisão de quem assiste. Aviso de segurança e limite do estudo não saem para poupar tempo.
- Um vídeo responde a uma pergunta. "O que o teste achou" e "como fazer o exercício" podem ser dois vídeos.

## 5. Antes de fechar

Rever a prévia inteira e responder em `logs/direcao.md` do vídeo, com o segundo exato:

1. A história continua visível durante a explicação?
2. Há trecho em que os letreiros fazem quase todo o trabalho?
3. Cada quadro tem um foco claro?
4. O final retoma algo do começo, com outro sentido?
5. Uma observação concreta: o que funcionou e o que foi ajustado.

Se o `piso.py` acusar plano parado, corrigir ou explicar o trecho no mesmo arquivo; sem isso, o P3 fica bloqueado.

## 6. Vídeos 72 a 85: só imagem, sem voz nova

A voz já foi gerada, então texto e duração ficam. O ganho está em levar o trecho do estudo para dentro da história. Propostas de partida, a conferir com a fonte de cada um. Ordem: primeiro os mais parados.

| Vídeo | Plano médio | Problema na prévia | Mudança de imagem |
|---|---|---|---|
| 73 tríceps | 6,7 s | O assalto some dos 15 aos 55 s | O teste acontece no banco: um braço do refém no alto, outro ao lado. O bandido larga a banana para contar. Pilhas de moedas em 20 e 14. O refém ensina o exercício ao bandido |
| 81 posterior | 6,5 s | Sala rosa com máquinas e barras | Dois quartos lado a lado, um com a mesa e outro com a cadeira. O crítico anota com fita métrica: 14 e 9. A chave do quarto volta no final |
| 83 música | 5,5 s | A rádio some por quase todo o vídeo | Tudo entra pelo estúdio: estudos são cartas de ouvintes, o volume é o botão da mesa de som, o Supino segue na linha. O disco da balada volta |
| 85 bíceps e RH | 5,0 s | Sala verde com máquinas e barras | Resultados viram horas no relógio de ponto: 6 e 6; 11 e 5. Remada e Rosca são dois funcionários no guichê. A senha volta no final |
| 74 sono | 4,3 s | O livro de história some no estudo | Cada trecho é uma página que vira. Os pedreiros mostram a queda: 100 tijolos contra 82 no mesmo tempo. O médico entra no reino |
| 82 mingau | 4,3 s | Sala verde alternada com o palco | Os agachamentos são feitos no palco, com três tigelas cobertas e o placar 38, 44 e 43. A tampa revela o falso |
| 77 glúteo | 4,1 s | Sala roxa no estudo e na prática | Participantes na plateia, os dois exercícios feitos no palco, empate com dois corações iguais. O buquê volta com o sofá |
| 80 drop set | 4,1 s | Boneco em sala azul | Tudo na loja: o relógio da parede marca metade, o vendedor tira o peso da prateleira a cada desconto |
| 72 soja | 4,0 s | Sala azul com copos e barras | O estudo acontece na mesa de jantar da família: dois lados, mesma meta, mesmo 1,2 kg. A mãe assiste e segura o desmaio |
| 79 carga | 3,8 s | Sala laranja entre as falas do debate | A apuração acontece no palanque. Os degraus de 8 a 12 levam ao púlpito. O voto em branco volta |
| 78 ferro | 3,7 s | Sala verde com prato e barras | O resultado passa pela porta do intestino: 20 ferros contra 33, na mesma proporção de 65%. O café segura a porta |
| 84 ovo | 3,6 s | Sala laranja com barras | Os números ficam no consultório: três ovos e seis claras na mesa de centro, os dois lados do sofá no mesmo nível |
| 76 álcool | 3,0 s | Tabela dos três dias e barras | Três embarques e três aviões que perdem altitude: 100, 76 e 63 |

O 71 e o 75 já tinham passado pelo P3 quando esta direção foi escrita. Não refazer sem pedido.

**Ciência na imagem:** "altitude", "tijolos" e "horas" são comparações, não resultados. A etiqueta com o que foi medido e a ressalva da fala continuam na tela.

## 7. Regras permanentes

As três propostas que estavam aqui foram aprovadas pelo dono em 29/12/2026. O texto em vigor está na seção 3.9 do `METODO_LUME.md`.

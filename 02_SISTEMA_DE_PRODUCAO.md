# Sistema editorial e de produção

Entregável D. Esta é a visão do processo; as regras completas de execução estão em [PROMPT_PRODUCAO.md](PROMPT_PRODUCAO.md), que vale em caso de dúvida.

## Como funciona

O trabalho avança por quatro portões. Nada passa para a fase cara (render) sem resolver a anterior.

```text
PAUTA E CIÊNCIA ─► [P1 ciência] ─► ROTEIRO E STORYBOARD ─► [P2 roteiro] ─► VOZ E PRÉVIA ─► [P3 prévia] ─► RENDER E ACABAMENTO ─► [P4 você assiste] ─► PUBLICAÇÃO SUA ─► MÉTRICAS
```

| Portão | Quem decide | Bloqueia quando |
|---|---|---|
| P1 Ciência | Claude, com validador | Existe frase factual sem fonte adequada |
| P2 Roteiro | Claude, com rubrica | Gancho enganoso, texto sem progressão, cena sem função |
| P3 Prévia | Claude, assistindo a quadros | Anatomia incorreta, legenda ilegível, voz diferente de Ludo |
| P4 Final | **Você**, com som | Qualquer coisa que incomode, ou falta da sua aprovação |

Nos **três primeiros vídeos**, você também aprova a narração e três quadros-modelo. Depois, só o vídeo final.

## As 19 etapas

| # | Etapa | Entrada | O que fazer | Saída | Só avança se |
|---|---|---|---|---|---|
| 1 | Descoberta | Banco de ideias, buscas, comentários | Registrar perguntas reais, com o link de onde surgiram | `ideias\banco_de_ideias.csv` | Tema é de saúde e não repete ângulo |
| 2 | Seleção | Banco pontuado | Pontuar 12 critérios e comparar as três melhores | Pauta escolhida, com motivo | Nota ≥65 e nenhum veto |
| 3 | Pesquisa | Pergunta central | Diretriz ou revisão primeiro, estudo original depois | `pesquisa\notas.md` | Duas fontes, sendo uma primária ou oficial |
| 4 | Verificação | Notas | Uma linha por afirmação, com população, desenho, efeito e limite | `fontes\afirmacoes.csv` | **P1** |
| 5 | Conceito | Afirmações | Uma frase: "O espectador vai entender que…", mais uma metáfora visual | `roteiro\conceito.md` | Cabe em uma frase |
| 6 | Gancho | Conceito | Cinco aberturas de tipos diferentes, com quadro 0 descrito | `roteiro\ganchos.md` | Vencedor ≥8 e fiel aos fatos |
| 7 | Roteiro | Gancho | Escrever para fala, cortar o que não acrescenta | `roteiro\roteiro.md` | Leitura sem tropeço |
| 8 | Storyboard | Roteiro | Todos os campos obrigatórios por cena | `storyboard\storyboard.md` | **P2** |
| 9 | Direção visual | Storyboard | Escolher linguagem, paleta e referências anatômicas | `storyboard\referencias.md` | Cada estrutura tem referência |
| 10 | Cenas | Direção | Reaproveitar, modelar, animar, ver folhas de quadros | `cenas\cena.py` | Folhas sem erro |
| 11 | Narração | Roteiro final | Um pedido ao Gemini por vídeo, alinhar palavras | `audio\voz\`, `tempos.json` | Voz é Ludo; texto completo |
| 12 | Edição | Voz e cenas | Prévia inteira de baixa resolução, com som | `renders\previa.mp4` | **P3** |
| 13 | Legendas | Tempos | Legenda na tela e SRT com os mesmos tempos | `legendas\` | Dentro da área segura |
| 14 | Revisão científica | Prévia e tabela | Reler cada frase **e cada imagem** contra a fonte | `logs\revisao_cientifica.md` | Nenhuma divergência |
| 15 | Controle de qualidade | Render final | Rubrica de 10 notas e bloqueios | `logs\rubrica.md` | Média ≥8 e mínimos atingidos |
| 16 | Exportação | Vídeo aprovado | Master, verificação técnica, SRT e capa | `final\` | Verificação técnica sem falha |
| 17 | Preparação | Master | Título, descrição, fontes, rótulo de IA por rede | `final\publicacao.md` | **P4** |
| 18 | Métricas | Você publica e informa os números | Registrar em 24 h, 7 e 28 dias | `metricas\metricas.csv` | Dado ausente fica vazio, nunca estimado |
| 19 | Aprendizado | Métricas de vários vídeos | Comparar com a mediana do canal; propor um teste | `metricas\hipoteses.csv` | Uma variável por teste |

Quando a voz fica pronta (11), os tempos podem ajustar a animação (10). É esperado: as cenas usam palavras, não segundos.

## O que é automático e o que depende de você

| Automático | Claude decide e registra | Precisa de você |
|---|---|---|
| Pastas, prévias, render, legendas, SRT, volume, exportação, verificação técnica, retomada | Pauta, gancho, roteiro, câmera, reaproveitamento, correções | Ouvir a voz, aprovar o final, publicar, informar métricas, qualquer custo, trocar a voz, apagar arquivos |

## Primeiras pautas para avaliar

Sementes derivadas dos padrões observados. **São perguntas, não fatos verificados**; todas passam pelas etapas 2 a 4.

| Pergunta | Categoria | Por que pode funcionar | Cuidado |
|---|---|---|---|
| Por que o rosto às vezes "congela" com sorvete? | Curiosidade | Experiência comum; caminho visual do nervo | Mecanismo pode não ser consenso |
| O que se mexe quando você estala os dedos? | Corpo humano | Som que todos conhecem | Já explorado; exige ângulo novo |
| Como o oxímetro lê o sangue através da unha? | Tecnologia | Luz atravessando o dedo é muito visual | Mencionar limites, como diferenças por tom de pele |
| Por que a barriga ronca mesmo sem fome? | Curiosidade | Constrangimento universal; bom para enviar | Diferenciar de sintoma |
| O que uma vacina deixa no corpo depois que some? | Ciência | Revelação de memória imune | Conferir com Ministério da Saúde |
| Por que os dedos enrugam na água? | Curiosidade | Crença comum contra o papel do nervo | Função do enrugamento ainda é debatida |
| Como uma prótese recebe o sinal do músculo? | Tecnologia | Movimento e sinal visíveis | Não prometer resultado universal |
| O que muda no músculo no dia seguinte ao treino? | Saúde e cotidiano | Desfaz crença popular | Conferir revisões recentes |
| Quanto do sangue passa pelos rins em um minuto? | Corpo humano | Número surpreendente e fluxo visual | Usar faixa e condição corretas |
| O que a ressonância realmente "enxerga"? | Tecnologia | Curiosidade com medo do barulho | Simplificar sem errar a física |

## Metas de eficiência

São metas a medir, não promessas.

- Um pedido de voz por vídeo, no máximo três com correções.
- Nenhum render final sem prévia aprovada.
- Pelo menos metade dos objetos reaproveitada a partir do quinto vídeo.
- Correção de uma cena não refaz as demais.
- Tempo de render, pedidos de voz e espaço usado registrados em `logs\custos.csv`.

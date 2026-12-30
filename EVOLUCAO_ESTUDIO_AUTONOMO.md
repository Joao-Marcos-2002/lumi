# Estúdio autônomo: diagnóstico, arquitetura e plano

**Situação em 29/12/2026:** a fase 1 (espectador cego) foi aprovada pelo dono e está em uso; ver a seção 3.8 do método. As outras fases continuam como proposta. O texto abaixo é o original.

28/12/2026. **Proposta, nada implantado.** Nenhum código, método, prompt ou vídeo foi alterado. A prova de conceito está em `PROVA_DE_CONCEITO_ENJOO.md`.

Como ler as afirmações: **[medido]** vi no nosso disco ou testei; **[estudo]** está na fonte citada; **[aposta]** é recomendação minha, ainda sem prova.

## Resumo

1. A parte técnica já é quase autônoma. O que ainda depende do dono é saber **se a história se entende e se tem graça**.
2. A melhor mudança não é gerar vídeo por IA nem criar oito agentes. É acrescentar **um espectador cego**: um revisor que não conhece o roteiro, o método nem a intenção, e conta o que entendeu.
3. Recomendo três papéis separados, não oito: quem cria, quem confere a ciência e quem assiste. O resto é código que já existe.

## A. Diagnóstico

### O que já funciona e deve ficar

- **Motor próprio de animação** (`palco.js`, `boneco.js`, `elenco.js`, `elenco2.js`, `lugares3d.js`): personagem consistente, legenda, luz e câmera por código, sem custo por geração. **[medido]**
- **Trabalho de máquina por vídeo:** de 3 a 11 minutos somando voz, prévias e finais, nos vídeos 24 a 32. Não inclui escrever a cena. **[medido]**
- **Refaz só o que mudou:** quadros iguais são reaproveitados; cada portão cai se o que ele aprovou mudar. **[medido]**
- **Validador de roteiro e fontes:** bloqueia voz sem fonte, sem trava de coerência ou com texto diferente do aprovado. **[medido]**
- **Exame técnico:** formato, volume, tela preta, imagem parada, tremor e som em cima de palavra. **[medido]**

### Onde falha

| Problema | Prova | Consequência |
|---|---|---|
| A história depende do dono | Os vídeos 28 a 32 tiveram, todos, roteiro refeito ou reescrito depois de intervenção dele | É o maior freio à autonomia |
| Quem escreve é quem aprova | O 32 passou em P1, P2, P3 e no exame técnico, e o dono não entendeu o objetivo das cenas depois dos 20 s | Os portões medem forma, não compreensão |
| A nota de qualidade não é usada | `rubrica.md` tem nota em 2 dos 36 vídeos | O critério "média 8" existe só no papel |
| Não há aprendizado com o público | `metricas.csv` e `hipoteses.csv` só têm cabeçalho | Não sabemos o que segura o público |
| Ninguém ouve o vídeo | O Claude não ouve; o código mede volume e pausas | Entonação e timing do som dependem do dono |
| O motor 2D não está no histórico do git | `palco.js`, `boneco.js`, `elenco.js` e outros 11 itens nunca foram registrados; o último registro é de 12:56 de 28/12 | Risco de perder a peça mais valiosa do sistema |
| Regras espalhadas | Método, Aprendizados, Prompt, Sistema e Plano se sobrepõem | Mais leitura por vídeo e risco de contradição |

Não há skills próprias do projeto nem agentes separados: tudo é feito por um Claude só, guiado por arquivos. O `02_SISTEMA_DE_PRODUCAO.md` ainda descreve a voz Ludo e está desatualizado.

### Teste do espectador cego (feito agora) **[medido]**

Quatro críticos independentes receberam, cada um, quadros a cada 1,5 s e a legenda de um vídeo. Não sabiam o que o dono achou.

| Vídeo | O que o dono disse | O que o crítico cego disse | Bateu? |
|---|---|---|---|
| 32 | Não entendeu o objetivo das cenas depois dos 20 s | Refazer; perdeu-se aos 24 s | Sim no trecho; o motivo foi outro |
| 27 | Confuso perto dos 18 s; piadas soltas | Refazer; perdeu-se aos 14 s; azeitona e cotovelo sem motivo | Sim |
| 24 | Muito bom | Aprovar; melhor piada é o discurso do polegar | Sim |
| 30 | Aprovado; adorou a língua de sogra | Refazer; interesse cai aos 18 s, no estudo | **Não**, mas acertou o final como melhor momento |

**Conclusão:** ele localiza bem o ponto fraco, mas é exigente demais para decidir sozinho. São só quatro vídeos, sem som; é um bom sinal, não uma prova. Cada crítico levou de 11 a 21 segundos.

## B. Recomendação criativa

**Preservar:** seriedade diante do ridículo, ciência limpa, final que retoma o começo, princípio "nada é obrigatório" (método 3.4).

**Incorporar**

- **O mecanismo do corpo gera a piada.** Quando a graça e a ciência são a mesma ideia, explicar não interrompe a história. É o ponto comum entre o que funcionou no 24 e no 30. **[aposta]**
- **O desejo dito cedo e mantido até o fim.** É a lição do 32.
- **Anotar onde o dono riu** e usar esses exemplos na criação. **[aposta]**

**Evitar:** memes colados, piada em toda cena, final com fórmula fixa e nota automática de "engraçado".

### O que cada referência ensina

| Referência | O que demonstrou | O que usar |
|---|---|---|
| [Humor Mechanics](https://arxiv.org/html/2405.07280v1) | Piadas curtas em etapas tiveram nota 2,72 contra 2,56 do pedido direto, em 5. A diferença ficou no limite da significância, e piadas muito boas quase não apareceram | Rascunhar várias saídas ajuda pouco. Já fazemos; não automatizar mais |
| [DeHumor](https://arxiv.org/abs/2107.08356) | Ferramenta para decompor humor em preparação, repetição, pausa e volume; avaliada com estudos de caso e entrevistas | Anotar preparação, virada e pausa de cada piada aprovada |
| [FunnyNet-W](https://arxiv.org/html/2401.04210v1) | Som, imagem e texto juntos detectam momentos engraçados em sitcoms; só legenda não basta | Revisar com som. Não instalar: aprendeu com risadas de sitcom, não com humor seco |
| [Dramaturge](https://arxiv.org/html/2510.05188v2) | Revisar primeiro a história toda e depois a cena melhorou roteiros longos, também para 42 roteiristas; o ganho quase para depois de 3 rodadas | Ordem global → cena e limite de rodadas |
| [CritiCS](https://arxiv.org/html/2410.02428v1) | Críticos com critérios diferentes deixaram planos mais interessantes (85% contra 58%) e criativos (84% contra 57%), em histórias longas em inglês | Críticas de tipos diferentes; não oito críticos iguais |
| [SeqBench](https://arxiv.org/html/2510.13042v1) | O melhor de 8 geradores de vídeo teve 0,252 de coerência em ações em sequência; mostram efeito antes da causa | Não entregar história causal a gerador de vídeo. Modelos de 2025; os atuais podem ser melhores |
| [GenMedia](https://github.com/GoogleCloudPlatform/genmedia-creative-studio) | Exemplo de como dividir skills em produtor, editor, som e voz. O próprio projeto diz que é demonstração, sem suporte oficial | Copiar a ideia de separar funções, não instalar |

**Complementares**

- [v-HUB](https://arxiv.org/html/2509.25773v2): os modelos ainda têm dificuldade com humor visual, e o som ajuda a maioria. Reforça que a palavra final sobre graça é humana.
- [Um agente ou vários](https://arxiv.org/abs/2604.02460): com o mesmo gasto, um agente só iguala ou supera vários em raciocínio de várias etapas. Não testou criação.
- [Autopreferência](https://escholarship.org/uc/item/6nk8f4xn): modelos tendem a avaliar melhor o próprio texto; o tamanho do efeito é discutido. Li só o resumo da busca.
- [Jovens de 18 a 25 anos](https://scholarsbank.uoregon.edu/bitstreams/088eb9ba-85fb-41a9-a039-89ed688295c2/download): vídeo de ciência cheio de memes foi mais engraçado, mas deixou sensação um pouco pior.
- **Lacuna:** não achei estudo sobre pós-ironia em saúde no Brasil, nem método confiável para medir graça automaticamente.

## C. Arquitetura proposta

```text
"pode produzir"
      │
 1. CRIADOR (um Claude): tema → fontes → história → humor → storyboard
      │
 2. CONFERENTE DE CIÊNCIA (contexto novo): recebe só as frases e as fontes
      │
 3. ESPECTADOR CEGO, só áudio (contexto novo): recebe só as falas ── até 2 rodadas
      │
 4. voz (1 geração) → cenas → sons → prévia          [código que já existe]
      │
 5. exame técnico                                     [código que já existe]
      │
 6. ESPECTADOR CEGO, vídeo (contexto novo) ── até 2 correções, só no trecho apontado
      │
 7. final → entrega → você assiste e publica → números e "onde riu" voltam para o passo 1
```

| Função pedida | Quem faz | Por quê |
|---|---|---|
| Pesquisador, diretor criativo, roteirista, diretor audiovisual, produtor, editor | Um Claude só | Todas precisam do mesmo contexto; dividir faz perder intenção e repetir leitura |
| Revisor científico | Contexto separado | No 28, a auditoria usou frase do próprio roteiro como prova |
| Crítico audiovisual | Contexto separado e cego | No 32, quem conhecia a história não viu o problema |
| Montagem, legenda, volume | Código | Mais barato e sempre igual |

**O espectador responde:** o que entendeu; o que o personagem quer; para que serve cada cena; onde se perdeu; o que surgiu do nada; o que aprendeu; se imagem e fala combinam. Ele aponta o trecho e uma correção mínima, sem reescrever.

**Limite honesto:** ele vê quadros e legenda. Som, entonação e o tempo exato da pausa ficam com as medições e com o dono, até existir um revisor que ouça (fase 4).

## D. Plano, do maior ganho para o menor

| Fase | O que muda | Custo | Precisa do OK? |
|---|---|---|---|
| 0 | Registrar o motor 2D no git local | Minutos, grátis | Sim |
| 1 | Espectador cego nos passos 3 e 6, testado no piloto | Menos de 1 min de espera por revisão | Sim |
| 2 | Conferente de ciência separado | Parecido | Sim |
| 3 | Biblioteca de humor: um arquivo com aprovados, rejeitados, motivo e segundo exato | Pouco; já há material dos vídeos 23 a 32 | Sim |
| 4 | Revisor que ouve o vídeo (Gemini) | Ver F | **Sim, envia o vídeo ao Google** |
| 5 | Preencher métricas a cada vídeo publicado | Alguns minutos seus por semana, no começo | Sim |
| 6 | Unir as regras repetidas num arquivo só | Uma sessão | Sim, só depois do piloto |

**Parada:** se o espectador cego não ajudar em 5 vídeos, sai. Ajudar significa apontar antes o que o dono apontaria depois.

### Biblioteca e aprendizado

Por exemplo guardado: vídeo e segundo, preparação, virada, pausa, som, o que o dono disse e a hipótese do motivo. Regras para não virar cópia de tendência:

- só o dono marca "aprovado" ou "rejeitado";
- número de público muda uma decisão só depois de aparecer em 3 vídeos ou mais, e uma variável por vez;
- a biblioteca é lida para entender o princípio, nunca para repetir a mesma piada;
- identidade e ciência não mudam por causa de métrica.

O Instagram oferece por API tempo médio assistido, compartilhamentos, salvamentos e taxa de quem pulou ([documentação](https://developers.facebook.com/docs/instagram-platform/reference/instagram-media/insights)). Exige conta profissional e permissões. No TikTok não confirmei tempo assistido na API; começar à mão.

## E. O que roda sozinho

| Sozinho | Só com você |
|---|---|
| Tema, fontes, roteiro, humor, storyboard, cenas, sons, montagem, legenda, revisões e correções dentro dos limites | Publicar, capa e textos, gasto novo, segunda geração de voz, trocar a voz |
| Uma geração de voz por vídeo do lote | Dizer se teve graça |

O alvo realista é: você autoriza o lote e assiste ao final. Tirar também essa última olhada, hoje, seria confiar numa avaliação de humor que os estudos mostram ser fraca.

## F. Custos por vídeo de 45 s

| Item | Hoje | Com a proposta | Se as cenas fossem geradas por IA |
|---|---|---|---|
| Imagem e animação | US$ 0 | US$ 0 | US$ 3,15 em 720p ou US$ 4,68 em 1080p, numa tentativa só |
| Regenerações | US$ 0 | US$ 0 | 3 tentativas por cena: US$ 9 a 14 no total |
| Voz | Cerca de US$ 0,12 | Igual | Igual |
| Processamento | 3 a 11 min da sua máquina | Mais uma prévia por correção | Montagem apenas |
| Revisão cega | Não existe | Uso do seu plano do Claude | Igual |
| Revisão com som | Não existe | Cerca de US$ 0,04 por revisão, ou grátis no plano gratuito | Igual |

**Como cheguei aos números**

- **Gerador de vídeo:** o Veo 3.1 saiu da API do Gemini; o substituto é o Gemini Omni 1.2 Flash, a US$ 0,07 por segundo em 720p e US$ 0,104 em 1080p, com clipes de 3 a 15 s ([preços](https://ai.google.dev/gemini-api/docs/pricing), [aviso do Veo](https://ai.google.dev/gemini-api/docs/video)). Não aceita áudio de referência, então a nossa voz entraria só na montagem.
- **Voz:** plano Starter a US$ 6 com 30 mil créditos, segundo sites de terceiros; supõe 1 crédito por letra e cerca de 560 letras por vídeo. Conferir no painel.
- **Revisão com som:** cerca de 300 tokens por segundo de vídeo ([documentação](https://ai.google.dev/gemini-api/docs/video-understanding)), no modelo Gemini Helium. **No plano gratuito, o Google usa o conteúdo para melhorar os produtos dele.**
- Uso do Claude em dinheiro: não medi.

### Ferramentas

| Ferramenta | Decisão | Motivo |
|---|---|---|
| Motor próprio e FFmpeg | Manter | Grátis, consistente, aprovado |
| ElevenLabs (Will Deep) | Manter | Voz aprovada |
| Gemini TTS (Ludo) | Reserva | Mais barata, mas não é a voz atual |
| Gemini para assistir | Testar, se você autorizar | Único item daqui que cobre o som |
| Gemini Omni | Não usar nas histórias | Preço, continuidade e estilo diferente do canal. Poderia servir para um plano isolado |
| Remotion | Não usar | É grátis para pessoa física, mas repetiria o que o motor já faz |
| Gerador de imagens | Não usar por ora | Os personagens já são desenhados por código |

## H. Quando o vídeo está bom o bastante

**Bloqueia sempre**

1. Ciência sem fonte, ou imagem que ensina algo errado.
2. O espectador cego não consegue recontar a história, ou não sabe o que o personagem quer.
3. Alguma cena com nota 0 de entendimento.
4. Dois espectadores se perdem no mesmo trecho (até 3 s de distância).
5. Falha técnica ou legenda cobrindo rosto ou informação.

**Não bloqueia sozinho:** um "refazer" de um crítico só, piada que ele achou fraca, gosto. Fica anotado. Foi assim que o 30, aprovado por você, teria sido barrado por engano.

**Limites contra ciclo infinito**

- roteiro: 2 rodadas; prévia: 2 correções; voz: 1 geração;
- cada correção mexe só no trecho apontado e precisa citar o defeito;
- se a correção piorar, volta a versão anterior;
- acabou o limite, o vídeo sai como "precisa de você", com o trecho e a dúvida, e o lote segue.

## Fora do alcance hoje

- Garantir que um vídeo é engraçado sem uma pessoa.
- Prever retenção: ainda não temos nenhum número registrado.
- Julgar a interpretação da voz sem ouvir.

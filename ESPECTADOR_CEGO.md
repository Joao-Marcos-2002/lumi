# Espectador cego: perguntas prontas

Regras de uso na seção 3.8 do `METODO_LUME.md`. Abrir um subagente novo, em modelo barato (sonnet). Não dizer o que se espera, o que mudou nem o que outro revisor achou. Repassar as respostas como opinião de um revisor, nunca como opinião do dono.

**Registro obrigatório:** salvar em `logs/espectador.md` do vídeo, com os títulos `## Roteiro` e `## Prévia`, a resposta resumida e o que foi corrigido. O `piso.py` procura esses dois títulos.

## 1. Leitor do roteiro (antes da voz)

> Você é um espectador brasileiro de 22 anos. Não abra arquivos nem use ferramentas. Abaixo está só a narração de um vídeo curto de humor seco sobre ciência; o narrador é sério como em documentário. Seja honesto: pode estar ótimo ou ruim, e não invente defeito.
>
> [falas numeradas, sem descrição de imagem]
>
> Responda curto: (A) reconte em 2 frases; (B) o que o personagem quer e em qual fala aparece; (C) nota 0-2 de entendimento por fala, com motivo só quando não for 2; (D) onde se perderia, ou "nenhum"; (E) algo solto, ou "nada"; (F) o que acontece no final; (G) frase ambígua ou difícil de ouvir; (H) APROVAR ou REFAZER e, se refazer, uma única mudança mínima.

Com abertura de antecipação (3.7), acrescentar: "em que ordem as coisas aconteceram?"

## 2. Espectador da prévia

Preparar: `bash ferramentas/cego.sh VIDEO`, em `projeto`. Gera `cache/cego/quadros.png` e `legenda.srt`. Esperar o revisor terminar antes de rodar para outro vídeo.

> Você é um espectador brasileiro de 22 anos vendo um vídeo curto vertical pela primeira vez. Leia SOMENTE estes dois arquivos: cache/cego/quadros.png (da esquerda para a direita, de cima para baixo, 1 quadro a cada 1,5 s, 8 por linha; o primeiro é 0 s) e cache/cego/legenda.srt. Você não ouve som. Seja honesto: pode estar ótimo ou ruim; não invente defeito e não elogie por educação. Não edite nada.
>
> Responda curto: (A) conte a história em 2-3 frases; (B) o que o personagem quer e em que segundo ficou claro; (C) o que causou o problema e o que ajudou; (D) tabela por cena: tempo, "esta cena existe para...", nota 0-2; (E) em que segundo se perdeu, ou "nenhum"; (F) algo surge do nada ou contradiz a fala; (G) rosto, texto ou legenda coberto, cortado ou ilegível, com o segundo; (H) melhor e pior momento de humor; (I) em que segundos o personagem e o lugar da história somem da tela, ou "nunca"; (J) APROVAR ou REFAZER e, se refazer, só o trecho e a menor correção.

## 3. Histórico

| Vídeo | Etapa | Resultado | O dono concordou? |
|---|---|---|---|
| 24 | Vídeo pronto | Aprovar | Sim |
| 27 | Vídeo pronto | Refazer, perdeu-se aos 14 s | Sim |
| 30 | Vídeo pronto | Refazer, trecho do estudo | Não, o dono aprovou |
| 32 | Vídeo pronto | Refazer, perdeu-se aos 24 s | Sim |
| Piloto do enjoo | Roteiro e duas prévias | Aprovar; achou legenda cobrindo carimbo e grupo do teste confuso | Sim, vídeo aprovado |
| 34 | Roteiro e duas prévias | Aprovar; apontou letreiro aceso em "alarme desligado" e chama apagada durante o aperto | Ainda não avaliou |
| 35 | Roteiro e prévia | Aprovar; apontou legenda sobre rótulos do gráfico | Ainda não avaliou |
| 36 | Roteiro (duas versões) e prévia | Aprovar; apontou "elas" sem dono, saliva que só escurecia e escova longe da boca | Ainda não avaliou |
| 37 | Roteiro e prévia | Aprovar nas duas; apontou selo sobre a grade, legenda em rostos e dobra da coberta que parecia braço | Ainda não avaliou |
| 38 | Roteiro e prévia | Aprovar nas duas; apontou legenda em rostos, mastigação parada e personagem flutuando | Ainda não avaliou |
| 39 a 43 antigos | Roteiros | Os cinco aprovados; trocas de "ele/ela" sem dono e uma comparação sem verbo | Ainda não avaliou |
| 39 a 43 | Roteiros e prévias | Correções só de imagem em até duas rodadas por vídeo: legenda sobre rostos, sigla sem nome, ação que não aparecia | Ainda não avaliou |
| 44 a 50 | Roteiros e prévias | Refazer na maioria das primeiras prévias, sempre por gráfico ou rosto sob a legenda e por ação narrada que não aparecia; corrigido na imagem | Ainda não avaliou |
| 51 | Roteiro e duas prévias | Refazer; depois publicar, com ajustes no gráfico e na bicicleta | Ainda não avaliou |
| 52 | Roteiro e duas prévias | Refazer nas duas; última versão conferida só por mim | Ainda não avaliou |
| 53 a 60 | Roteiros e duas prévias cada | Ajustes pequenos em quase todas; apontou nome sob a legenda, contagem que termina depois da fala, exercício só em placa e gráfico sem dizer o que mede | Ainda não avaliou |
| 61 a 65 | Roteiros e prévias | Ajustes pequenos; no 63 pediu a ponta do pé destacada e tênis reconhecível; no 64, soro diferente do spray | Ainda não avaliou |
| 66 a 85 | Roteiros e prévias, em geral duas rodadas | Ajustes pequenos em quase todas; o 83 saiu como PUBLICAR na primeira. Apontou nome sob a legenda, barra zerada antes da fala, rótulo que muda entre gráficos e negação ambígua. Refeitos 73, 81, 83 e 85 passaram por nova rodada; nos outros nove, a pergunta sobre onde a história some foi respondida e explicada em `logs/direcao.md`. Correções finais conferidas só por mim | Só o 82 até agora: vídeo bom, mágico forçado |
| 86 a 88 | Roteiros e uma prévia cada | 86 e 87 aprovados; no 88 pediu mostrar a janela abrindo. **Não viu** os dois erros que o dono apontou no 86 (final ruim para quem segue o conselho e dado de um grupo só) | 86: reprovou o final e o dado |
| 89 a 91 | Roteiros e uma ou duas prévias | Com perguntas novas (onde, quando e por quê em cada corte; quem segue o conselho termina bem?; os dois grupos aparecem?), pegou personagem que ia embora e voltava, final bom desfeito e a placa que sumia | 91: reprovou o tema repetido e a piada final forçada; o espectador tinha pedido só para arrumar o entalo |
| 91 novo (celular no banheiro) | Roteiro e uma prévia | Leitor apontou dado de um lado só ("foi mais comum") e a fala mudou antes da voz; espectador viu que o "7 em 100" acendia tarde | Ainda não avaliou |
| 92 (suco no espelho) | Roteiro e uma prévia | Entendeu que o homem não parou; não sabia o que eram as bolinhas verde-água nem o número 889 no meio da queda, corrigidos. A legenda sobre a boca, criada numa dessas correções, foi achada só pelo Claude | Ainda não avaliou |
| 93 (truques para o calor) | Roteiro e uma prévia | Pegou gelo na bacia contra a fala "água fresca", legenda sobre a placa e hospital repentino; os três foram corrigidos | Ainda não avaliou |
| 94 (peso de frango, creatina) | Roteiro e uma prévia | Leitor não entendeu a conta da dose, que ganhou o exemplo de 70 kg; espectador estranhou o rosto de sofrimento no levantamento final, trocado por sorriso. As duas correções foram conferidas só pelo Claude | Ainda não avaliou |

**Perguntas a manter no pedido ao espectador (29/12/2026):** em cada troca de cena, onde estamos, em que momento e por que a próxima ação acontece; quem segue o conselho termina bem ou mal; os dados comparados mostram os dois lados.

Preencher a cada vídeo. Se em 5 vídeos ele não apontar nada útil antes do dono, propor a retirada.

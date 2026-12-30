# Método Lume

Leia este arquivo antes de cada vídeo e atualize depois de cada entrega ou retorno do dono. Ele guarda decisões. Detalhes técnicos ficam em `APRENDIZADOS.md`; as fontes do formato, em `PLANO_FORMATO_NOVO.md`.

## 0. Como os lotes andam

O dono não precisa repetir instruções. Qualquer sinal de seguir ("continua", "aprovado", "próximos", "pode produzir") ou um retorno sobre os vídeos entregues significa:

1. registrar o retorno na seção 3 e aplicar nos próximos, sem refazer o que já foi entregue, a não ser que ele peça;
2. ver em `PAUTA_TEMAS.md` o próximo lote; se não houver um escrito, escolher os temas na pauta e escrever;
3. produzir o lote inteiro sem pedir aprovação, um vídeo por vez, com uma geração de voz por vídeo e só com texto validado;
4. entregar cada vídeo na pasta dele, atualizar este arquivo, deixar o lote seguinte escrito na pauta e mandar um resumo curto.

Tamanho: 5 vídeos por lote, aprovado pelo dono em 28/12/2026. Se ele apontar queda de qualidade, voltar para 3.

Economia: poucas folhas de quadros por vídeo e correções juntas numa passada só. Sem crédito de voz, parar e avisar. Nunca publicar. Pergunta ou comentário sobre outro assunto não inicia lote.

### 0.1 Produção até acabar o crédito (pedido do dono, 29/12/2026)

Começa quando ele pede para produzir em sequência até acabar os créditos. O pedido vale para todos os lotes: terminar um lote ou um vídeo não é motivo para encerrar a resposta nem para perguntar se continua.

**Só parar quando:**
- o saldo de voz não cobrir o próximo roteiro (`ferramentas/voz_externa.py saldo`, consulta grátis; comparar com o número de letras da fala);
- o limite de uso do Claude interromper;
- a máquina ou uma ferramenta falhar e nenhum vídeo puder avançar, depois de duas tentativas diferentes de conserto;
- o dono mandar.

Nunca ligar cobrança extra, trocar de voz ou publicar para continuar. Esperar um render em segundo plano não é parar.

**Dúvida ou problema em um vídeo não para a fila.** Aqui, estas saídas valem no lugar de "perguntar" ou "parar" escritos em outras partes:
- dúvida de gosto: escolher a opção mais próxima do que ele já aprovou e anotar;
- história que não fecha ou fonte que não sustenta, antes da voz: trocar de tema e guardar o motivo na pauta;
- problema que sobra depois da voz: entregar como "precisa do dono", com o trecho, e seguir.

**Ao começar e ao retomar:** ler `PRODUCAO_CONTINUA.md`. Ele diz o que já está pronto e em que etapa o vídeo atual parou. Conferir se outro chat está produzindo; só um produz por vez. Nunca pedir voz para vídeo que já tem voz.

**Para o vídeo 20 sair como o primeiro:**
1. **Reler uma vez por lote** as seções 0.2, 1 a 3 e 5 e o estado. Se o chat foi resumido no meio do lote, reler também. Antes de cada vídeo, só o que for necessário.
2. **Rever a referência antes de animar:** abrir a folha final de um vídeo aprovado (24, 30, 33 ou piloto do enjoo; caminho em `PRODUCAO_CONTINUA.md`). Alternar entre eles.
3. **Economizar repetição, nunca etapa.** Fontes, trava, passe de humor, leitor cego, prévia, espectador cego e quadros em tamanho real acontecem em todos. Se o limite estiver acabando, fazer menos vídeos, não vídeos piores.
4. **Roteiro e animação ficam no modelo principal.** Subagente mais barato só para os revisores cegos.
5. **Rodar `ferramentas/piso.py VIDEO` antes do P3.** Ele acusa revisor cego não registrado e plano mais parado que o dos aprovados. Plano médio acima de 2,7 s bloqueia o P3 (seção 3.9). Passar no piso não prova que ficou bom.
6. **Não copiar a si mesmo.** Antes do roteiro, olhar a tabela de repetição do estado. Abertura, motor da graça, som e final não repetem os dos dois vídeos anteriores.
7. **Fim de cada lote:** ver as folhas finais dos cinco lado a lado com a de um aprovado e responder: algum está mais pobre, mais parado ou parecido demais? Corrigir a causa no lote seguinte, sem refazer os entregues. Depois escrever o próximo lote na pauta e seguir direto.
8. **Dois "precisa do dono" seguidos:** nos dois próximos, voltar ao formato mais seguro (uma premissa, um personagem com objetivo, sem recurso raro) e anotar a causa.
9. **Silêncio do dono não é elogio.** Sem retorno, não criar regra nova de humor nem concluir que uma piada funcionou. Lição técnica pode ir para `APRENDIZADOS.md`.

**Resumo ao dono:** duas ou três linhas por lote, sem pergunta no fim. Quando parar, dizer o motivo, os vídeos entregues, os que precisam dele e o saldo.

### 0.2 Mais qualidade por crédito (pedido do dono, 29/12/2026)

Vale mais que os trechos antigos sobre releitura e número de revisões. Não dispensa fonte lida, trava de coerência, portões, segurança nem conferência técnica.

**Uma vez por lote:** ler as regras, ver quadros do 24 e escolher uma ou duas melhorias prioritárias. Problema que se repete é corrigido no processo, não vídeo a vídeo.

**Antes da voz, em um passo só:** roteiro e imagem juntos. Em poucas linhas: pergunta, abordagem (seção 3.10), personagem se houver, ação do quadro 0, demonstração científica dentro da história, objeto que volta. Uma revisão objetiva cobre ciência, clareza, humor e direção. É aqui que se gasta atenção: depois da voz, tudo custa mais.

**Na produção:** uma voz por vídeo; reaproveitar peças; quadros soltos antes da prévia. Olhar sobretudo abertura, momento científico e final; outras cenas quando houver sinal de problema.

**Na revisão:** juntar tudo (piso, espectador, quadros) numa rodada só de correção. Conferir depois o trecho mudado e os vizinhos, não o vídeo todo. Segunda rodada só se sobrar erro de ciência, segurança ou áudio, defeito visual relevante ou item que bloqueia (3.8 e 3.9).

**Antes de qualquer gasto extra:** o problema é concreto? Prejudica compreensão, precisão, humor ou imagem? Dá para resolver no local ou com peça pronta? O ganho paga o custo? Um "não" encerra o assunto.

**Avaliação artística, quatro perguntas:** a abertura desperta curiosidade? A imagem ajuda a ensinar? A história continua durante a explicação? Tem personalidade e é agradável de acompanhar? Com quatro "sim" e os controles cumpridos, fechar.

**Resumo do lote:** vídeos concluídos, melhorias aplicadas, problemas corrigidos, gerações extras com motivo e uma prioridade para o lote seguinte.

## 1. O que nunca muda

- **Ciência correta.** A situação pode ser absurda; a explicação, não. Cada afirmação tem fonte lida antes de gerar a voz. Sem diagnóstico, cura, medo ou título mentiroso.
- **Humor levado a sério.** O narrador trata o ridículo como assunto grave e nunca avisa que é piada. Evitar gíria forçada, piada previsível, humor nojento e órgãos gritando ou brigando.
- **Gancho:** no primeiro quadro, o problema estranho já está acontecendo. Ver a seção 2.1.
- **Base visual e de humor:** o vídeo 24 é a referência aprovada para efeitos, clareza, humor e didática.
- **Capa e textos de publicação:** não fazer; ficam com o dono (28/12/2026). Em `conta(...)`, passar `None` no lugar dos textos e não escrever `capa()` na cena. Só se ele pedir: **título de capa** curto, verdadeiro e compreensível sozinho. Rosto grande.
- **Final, em todo vídeo novo:** só o convite falado, do tipo "Se gostou, curta e siga para mais". **Sem a pergunta ao espectador ("E você...?")**: o dono pediu para tirar em 29/12/2026, porque o convite já cumpre esse papel. Vale para vídeos novos. As palavras podem variar; o pedido de curtir e seguir, não. Contar essas palavras no roteiro, antes da voz, e mostrar o convite na tela. A piada final continua na imagem enquanto ele é dito.
- **Voz:** Will Deep, uma geração por vídeo do lote, já autorizada. Teste ou geração extra só quando o dono mandar.
- **Nunca publicar.**

## 2. O que muda conforme o tema

Escolha uma opção de cada linha e justifique em uma frase no roteiro. Não repita a mesma combinação em dois vídeos seguidos.

| Aspecto | Opções | Como escolher |
|---|---|---|
| Formato | documentário de coisa ridícula; investigação; percepção errada de uma parte do corpo; explicação direta com piadas de fundo | Percepção errada serve quando o corpo muda e volta ao normal. Investigação serve quando a causa é escondida. Explicação direta serve para tema útil. |
| Visual | personagem 2D em cenário 3D (padrão atual); 3D do Blender; 2D plano | 2D em 3D para história com atuação. Blender quando a forma do corpo é a prova. 2D plano só para vídeo muito simples. |
| Lugar | de 3 a 5 lugares por vídeo, com cores bem diferentes | A troca de lugar acompanha a virada da história. |
| Ritmo | corrido; seco, com silêncio depois da frase; crescente; caótico (seção 3.6) | Silêncio só depois de piada, nunca no meio da frase. |
| Som | tema clássico levado a sério; ambiente e efeitos; música que corta de repente | O som contradiz a imagem ou exagera algo banal. |
| Final | recuperação; assunto esquecido que volta; todos parados olhando | O último detalhe retoma algo do começo. |

## 2.1 Abertura (os primeiros 5 segundos)

1. **Quadro 0 em movimento e com algo mudando.** Personagem calmo esperando a primeira frase não serve.
2. **Dá para entender sem som.** Um elemento na tela mostra o problema crescendo: contador, placa, medidor. Mude o tipo de elemento a cada vídeo.
3. **Primeiro corte até 1 s** e pelo menos três planos até os 5 s.
4. **A piada vem de alguém que não percebeu** ou que reage de menos.
5. **Som desde o quadro 0**, com uma quebra no susto.
6. **O tema é dito antes de 1,5 s.** Resolver no roteiro, antes da voz.
7. **A causa continua escondida.** A abertura mostra o problema, nunca a resposta.
8. Sem vinheta, apresentação ou frase fixa de série antes do problema.
9. **Os 4 primeiros segundos são mais apelativos** (pedido do dono, 29/12/2026). Somar mais de um atrativo, escolhido pelo tema:
   - o erro ou o prejuízo que a pessoa reconhece em si, dito já na primeira frase;
   - pergunta direta ou afirmação que contraria o que ela acredita;
   - imagem forte: escala absurda, close, queda, objeto fora do lugar;
   - som marcante com causa visível e corte ou virada antes dos 4 s;
   - número grande e verdadeiro na tela, com a explicação ainda por vir.
   Apelativo não é enganoso: sem medo, sem promessa falsa, e o vídeo responde o que a abertura prometeu.
10. Muito de vez em quando, abrir com um trecho do que ainda vai acontecer (seção 3.7).
11. **Tema escrito na tela até os 2 s** (aprovado pelo dono, 29/12/2026; só vídeos novos). Poucas palavras, grandes, legíveis no celular e sem competir com a legenda. Pode estar num objeto da cena. Diz o assunto, não a resposta (item 7).

Depois da abertura ainda há uma segunda perda. No vídeo 1, a curva foi de 40% para 15%. Por isso, cada cena precisa avançar ou virar a situação, e a explicação entra depois da metade.

## 3. O que cada retorno mudou

| Vídeo | O que o dono disse | Regra que ficou |
|---|---|---|
| 1 | Queda forte de público nos primeiros segundos | Problema estranho já no primeiro quadro |
| 2 a 8 | Ele refez as capas | Rosto grande, prova na frente, título que se explica sozinho |
| 10 a 16 | Encurtar deixou frases telegráficas | Clareza antes da duração |
| 23, antes de produzir | Queria mais humor, sem piada avisada | Seriedade exagerada, gritos e quedas falsos usados com ironia |
| 23, depois | Ritmo melhor; animação "ainda muito pobre" | Personagem articulado, luz real, câmera em movimento e vários lugares |
| 24 | "Muito bom": efeitos, clareza, humor e didática ótimos; o início podia prender mais | Abertura refeita com contador, corte aos 0,8 s e pato encarando a câmera; seção 2.1 criada |
| 24, segunda abertura | Início melhorou um pouco e ainda pode crescer; começo de uma fala difícil de ouvir; não corrigir, só cuidar nos próximos | Conferir a primeira palavra de cada cena; buscar abertura mais forte já no roteiro |
| 25 a 27 | "Aprovado, 5 vídeos" (28/12/2026) | Personagens novos e histórias aprovados; os lotes passam a ter 5 vídeos |
| 25, depois | Fala "ninguém foi embora" (18 s) não se entende; o ventilador do fim "foi colocado aleatoriamente" | Virada dita devagar e conferida na voz; objeto do fim precisa ter sido preparado antes, como no vídeo do dedo |
| 26, depois | Estudo sem dizer o que pesquisava e com pratos no lugar de pessoas; pistas e promoção "sem sentido algum" | Estudo diz a pergunta que fez e mostra gente; o final sai da própria história |
| 27, depois | Confuso perto dos 18 s; piadas parecem aleatórias, sem ligação entre si | Cada cena existe por causa da anterior |
| 28 | Pediu ajuste e mandou o modo econômico com trava de coerência | Seção 3.2 obrigatória; a primeira versão falava em "a câmera" sem preparar isso na narração |
| 28, roteiro 2 | A auditoria usou frase do próprio roteiro como prova; "cinco por cento" valia só para dois filtros minerais | Separar impressão, evidência e história (seção 3.2); sem generalizar dado específico |
| 29, antes de refazer | Propôs personagem com objetivo humano, ligado ao que o corpo faz de verdade, tom menos tenso e espaço para a piada | Seção 3.3, em teste no 29 |
| 29 | Voz com um tranco no final; não dava para entender que era outra gota | Procurar silêncios no meio de frase e emendar sem nova geração; quem é outro personagem precisa de cor, objeto e placa diferentes, com o primeiro ainda na tela |
| 30, antes de refazer | Reescreveu o roteiro: a água oferecia café e ia embora, e a piada não explicava por que a placa ficava | Cada personagem entra porque a etapa anterior deixou uma tarefa pendente; a piada da falha já prepara a explicação |
| 30, versão 3 | Pediu vitória muito comemorada e, logo depois, tudo em vão porque o fio parou | A vitória pode causar a queda: a festa distrai todos e o público vê o problema voltar antes dos personagens |
| 30, final | "Aprovado"; gostou muito da placa nova soprando a língua de sogra, com o som: "coube bem" | Piada sonora no silêncio depois da queda: objeto já visto em cena, personagem sério, som real do objeto. Usar com medida, sem repetir o mesmo apito |
| 32 | Não entendeu o objetivo de nenhuma cena depois do segundo 20 | A pergunta já estava respondida aos 19 s e a segunda metade trocou de assunto a cada cena. Dizer na fala o que o personagem quer e por que importa; cada cena avança esse mesmo objetivo. Na auditoria, completar para cada cena: "esta cena existe para..."; se a resposta for só a piada, cortar |
| 32, versão 2 | Bugs na voz; não se explica por que todos olharam para o 8. Propôs: o 8 cresce, vira problema e ganha atenção; o coração aperta, o 12 cresce mais e o tampa | Toda virada precisa da causa mostrada logo antes dela; conselho médico não entra no meio da ação, vem como consequência. Não juntar duas gravações no mesmo vídeo |
| 32, versão 3 | Aprovado | Manter: cada cena causa a próxima, e o tamanho do personagem mostra a atenção que ele recebe; voz em gravação única |
| 33, antes de produzir | Trouxe um roteiro para avaliar e aprovou a versão reescrita | Se o personagem falhou numa cena, ele só consegue na seguinte se algo mudou entre as duas; o erro dele conduz a história, e a explicação entra como resposta |
| 33, depois | "Muito bom"; pediu dados mais visíveis e com mais significado: "mais repetição" ajuda menos do que dizer quanto a mais | Seção 3.5: o tamanho do efeito é dito na fala e aparece grande na tela |
| Piloto, enjoo no carro | "Aprovado" (29/12/2026), sem mudança no vídeo. Aprovou o espectador cego em todos os vídeos; pediu variar o ritmo, com histórias às vezes mais caóticas (referência: vídeo do dedo), e, muito raramente, abertura que antecipa o que vai acontecer | Seções 3.6, 3.7 e 3.8. Não disse onde riu nem comentou o som: não presumir qual piada funcionou |
| 29 a 70, amostra | Mandou avaliação (29/12/2026): personagens e premissas bons, mas placas, gráficos e salas de estudo interrompem a história; pediu o 24 como referência, sem refazer os antigos | `DIRECAO_PROXIMOS_VIDEOS.md`: ler antes do storyboard e antes do P3. O estudo acontece dentro do lugar da história |
| 82 | Vídeo bom, manter (29/12/2026). O mágico, porém, saiu forçado e sem graça: a única ligação com o tema era "transformar o mingau em falso" | O personagem precisa de relação direta com o assunto, não só com um detalhe do estudo. Teste na seção 3.1 |
| 41 | "Muito bom" (29/12/2026): não precisou forçar humor; conteúdo bem explicado e didático, boa narração e boa história | Referência de roteiro didático. Uma situação só (a obra contrata proteína) explica o mecanismo do começo ao fim; o dado vira conta de comida; a graça sai da própria situação |
| Próximos vídeos | Pediu abertura mais apelativa nos 4 primeiros segundos e, no fim, sempre algo como "se gostou, curta e siga para mais" (29/12/2026) | Seções 1 e 2.1. Não vale para os já entregues |
| 71 a 85 | "Os vídeos estão muito grandes mesmo, tente diminuir bastante nos próximos" (29/12/2026) | Seção 3.9: mirar 30 a 35 s, teto de 40 s, limite de 90 palavras com o convite |
| Fim dos vídeos | Com o convite de curtir e seguir, a pergunta "e você...?" não é mais necessária (29/12/2026) | Seção 1. Vale do 89 em diante |
| 86 | O músculo cresce e isso acaba em situação constrangedora: não faz sentido, porque a pessoa seguiu a recomendação. Dado comparado citava só um grupo. "Não repita esses erros" (29/12/2026) | Seção 3.2.1, itens 1 e 2 |
| 86 em diante | Mais atenção à continuidade narrativa e visual: em cada troca, onde estamos, em que momento e por que a próxima ação acontece (29/12/2026) | Seção 3.2.1, item 3 |
| 91 | Problema muito grande: já havia um vídeo com praticamente o mesmo assunto e ensinamento (o 30). Humor final, os dois entalando, muito repentino e forçado, sem graça (29/12/2026) | Seção 3.2.2; busca `ja_fiz.py` antes de todo roteiro |
| 88, versão 2 | Na cena do ventilador, o termômetro subia logo depois da dica que devia refrescar (29/12/2026) | Medidor na tela só muda com a causa visível antes dele, e nunca piora junto com o conselho. Conferir também o quadro em que a ação seguinte começa |
| 92, antes de produzir | Pediu mostrar os efeitos na aparência da pessoa, aos poucos, chegando a 100% só no fim do vídeo; sem aumento de mama (29/12/2026) | Mudança visual contínua: definir a porcentagem de cada cena no roteiro e guardar o ponto máximo para o último quadro |
| 92, na voz | "Cuidado para não deixar a entender que ele parou e depois mostrar ele careca"; mandou gravar só a fala corrigida, não tudo (29/12/2026) | O personagem não aparece enquanto a fala descreve quem fez o contrário dele; a frase que o traz de volta diz de que lado ele está. Correção de fala: gerar só a cena afetada |
| Sistemas energéticos, v3 | "Excelente vídeo, melhorou muito bem" (29/12/2026). Era um teste feito fora do fluxo; voz Ludo reaproveitada, imagem toda refeita | Seção 3.11 |

### 3.1 O humor pode ser absurdo; a história e a narração, não

A premissa pode ser maluca (o protetor é um segurança). Depois dela, tudo segue a lógica dessa premissa. Testes antes de gerar a voz:

**Premissa com ligação direta (retorno do 82):** sem o estudo, o personagem ainda teria a ver com o tema? Se ele só serve para encaixar uma analogia ou um detalhe do teste, trocar. Preferir quem vive o problema (a fome, o músculo, o prato, quem treina). Se nenhuma premissa encaixar bem, contar a situação real com humor leve: não é preciso criar um personagem para fazer piada.

1. **Ligação:** entre uma cena e a próxima cabe "por isso", "mas" ou "então". Se só cabe "e aí", a cena está solta: cortar ou ligar.
2. **Preparo:** todo objeto, personagem ou virada importante apareceu antes ou é consequência direta do que acabou de acontecer.
3. **Estudo:** a fala diz o que foi testado, e a imagem mostra pessoas fazendo aquilo.
4. **Só áudio:** ler o texto sem imagem. A história precisa fazer sentido sozinha.
5. **Sem óbvio:** a ligação que a imagem já mostra não vira frase.
6. **Virada audível:** ouvir ou medir a frase que muda a história; se correr ou sumir, reescrever antes de gerar.

### 3.2 Modo econômico com trava de coerência (pedido do dono, 28/12/2026)

Vale para todo roteiro, antes de gerar voz ou imagem. Sem explicar o processo e sem versões alternativas.

**Antes de escrever, em até 5 linhas:** conflito ou pergunta inicial; motor cômico único; descoberta científica que muda a situação; consequência que resolve ou transforma o conflito; elemento do início retomado no final.

**Cada cena:** avança o mesmo conflito; causa, corrige ou complica a seguinte; usa a ciência para mudar a interpretação da história; prepara o que será importante depois. Ligação só por "e depois": criar ponte lógica ou cortar. Não inventar piada para tapar buraco causal.

**Trava:** para cada transição, responder "por que a próxima cena acontece por causa desta?". Sem resposta clara, reescrever. Confirmar também:

- a premissa vale até ser corrigida explicitamente;
- a ciência responde à pergunta inicial;
- a conclusão não diz mais do que as evidências;
- o final paga algo preparado;
- nenhuma virada depende de algo que aparece do nada, **nem só na imagem: a narração sozinha também precisa preparar**.

**Coerência não é evidência.** Uma cena pode levar à outra e, mesmo assim, afirmar algo falso. Para cada fala de ciência, marcar o que ela é:

- **impressão:** o que parece ou o que se imagina. Dizer como impressão ("parece", "ganhou fama de"). "Tem fama" soa como qualidade real; "ganhou fama" mostra que é crença, pronta para ser corrigida;
- **evidência:** só o que a fonte mediu, com o objeto certo (qual filtro, qual grupo, qual condição);
- **história:** o que acontece com o personagem. Nunca serve de prova para a ciência.

Número de um caso específico não vale para a categoria inteira. Se a precisão não couber no tempo, cortar o dado, não a ressalva.

**No arquivo de fontes, `vale_para`:** as palavras do caso que a fonte mediu (`zinco|titânio`) ou `geral`. O validador bloqueia se a cena, ou a anterior, não disser essas palavras, e se o texto a narrar for diferente do que está em `roteiro/coerencia.md`. Ele não julga se o preenchimento está certo: isso continua sendo leitura da fonte.

**Saída enxuta:** A. mapa causal, uma linha por cena ("Cena N → portanto/mas → Cena N+1"); B. roteiro final, sem bastidor; C. auditoria, "Aprovado" ou "Revisado" e só o que mudou. Salvar em `roteiro/coerencia.md` do vídeo.

Se a cadeia não fechar, parar e indicar a cena que falta resolver, sem improvisar final.

### 3.2.1 Três correções do dono depois do 86 (29/12/2026)

Conferir no roteiro, antes do P2, e de novo na prévia.

1. **Quem segue o conselho termina bem.** O final não pode ser ruim ou constrangedor por causa do que recomendamos. No 86, a pessoa seguiu a dica, o músculo cresceu e isso a deixou numa situação ruim: não faz sentido e desmente o vídeo. Se a piada final pede que alguém se dê mal, é quem **não** seguiu, ou o obstáculo (o mosquito sem jantar, no 89).
2. **Dado de comparação mostra os dois lados.** Se a fala diz "cresceu mais", "menos" ou "tantas vezes", o valor do outro grupo aparece junto, na fala ou na tela, na mesma medida. No 86 só um grupo tinha dado. Sem o valor do outro lado, não apresentar como comparação.
3. **Continuidade entre cenas.** A cada troca, quem assiste precisa saber **onde** está, **em que momento** e **por que** a próxima ação acontece. Na prática:
   - levar o estudo para o lugar da história, com o mesmo fundo e os mesmos objetos, em vez de abrir uma sala nova;
   - manter posição, roupa, objetos e luz: se passaram cinco horas, a cena seguinte continua de noite;
   - salto no tempo sempre avisado na tela ("UM MINUTO ANTES");
   - terminar uma cena com o gesto que provoca a seguinte.

### 3.2.2 Duas correções do dono depois do 91 (29/12/2026)

1. **Tema repetido não entra em produção.** O 91 (fio antes ou depois) repetiu o 30: mesma placa morando no dente, mesma escova que não alcança o vão, mesmo fio que resolve. Pergunta nova não basta.
   - Antes do roteiro, rodar `ferramentas/ja_fiz.py palavra palavra...` com o assunto, os personagens e o conselho, e **ler o roteiro** dos vídeos apontados.
   - Trocar o tema se duas destas coisas forem iguais às de um vídeo feito: assunto, conselho que a pessoa leva, personagens, situação.
   - Escrever o resultado na evidência do P1: palavras buscadas, vídeos lidos e o que muda.
2. **A piada final é preparada.** No 91, os dois entrarem juntos e entalarem veio de repente e ficou forçado, sem graça.
   - A piada final sai de algo que já estava na história: um hábito, um objeto ou uma promessa mostrados antes, que voltam com outro sentido.
   - Tem tempo de preparação, acontecimento e reação; não cabe só numa frase entre o conselho e o convite.
   - Teste: tirando a última piada, a história sente falta dela? Se não sente, cortar e terminar no conselho.

### 3.3 Personagem com objetivo (opcional; aprovado pelo dono em 28/12/2026, em teste no 29)

Usar antes de escrever, junto do mapa causal.

1. **Uma linha:** o que ele quer e que fato do corpo realiza, impede ou corrige isso. Sem esse fato, não humanizar.
2. **O desejo explica o sentimento; a causa é do corpo.** Teste: tirando o personagem, a explicação continua correta? Conferir de novo antes do P1.
3. **Um objetivo só, sem biografia.** O absurdo de fundo, como o pato, não entra na narração.
4. **Clima em uma palavra** (curiosidade, vaidade, preguiça). Crise só se o tema pedir. O gancho precisa de algo estranho, não de perigo, e o narrador continua sério sem se comover.
5. **Um ou dois respiros** depois de piada, com reação visual e sem fala, nunca nos primeiros 5 segundos. Marcar no roteiro; o tamanho se ajusta depois da voz, sem gastar crédito.

Ter objetivo não basta: os vídeos 25 e 27 tinham e ficaram confusos, porque as piadas não vinham do mecanismo.

### 3.4 Passe de humor (em teste a partir do próximo roteiro)

Adaptado em 28/12/2026 das skills `causal-comedy-writing` e `comedy-writing`, a pedido do dono. Fazer uma vez, depois que a trava 3.2 fechar e antes da voz. Se uma piada quebrar a lógica, a clareza ou a ciência, ela sai.

**Nada aqui é obrigatório (dono, 28/12/2026).** Os itens são opções, não uma lista a cumprir. Usar o humor que melhor encaixar no momento e no vídeo adequado; se nenhum encaixar numa cena, ela fica sem piada. O 41 confirmou: explicação clara e história boa sustentam o vídeo com pouca piada (dono, 29/12/2026). Na dúvida entre uma piada encaixada à força e uma explicação melhor, ficar com a explicação.

1. **Dar nome ao motor.** Dizer em poucas palavras de onde vem a graça: lógica errada levada a sério, metáfora ao pé da letra, negação, inversão de status, mal-entendido que cresce, vitória que causa a queda. Se não der para nomear, ainda não há piada.
2. **Regra torta do personagem.** Uma frase: "ele sempre conclui que...". As reações dele saem dessa regra; ela é história, nunca causa do que o corpo faz.
3. **Surpresa que faz sentido olhando para trás.** Na piada principal, escrever o que o público vai supor e virar uma dessas suposições com algo já preparado.
4. **Não ficar com a primeira ideia.** Só para a piada principal, rascunhar umas dez saídas de tipos diferentes e escolher uma. As outras não vão para a entrega.
5. **A revelação fecha a frase.** A palavra que vira o sentido vai por último, e nada a explica depois. Vale para fala de piada; a de ciência segue a ordem mais clara. Não cortar palavra de ligação para chegar mais rápido.
6. **Detalhe exato no lugar do genérico.** "Jantar para dois esfriando" em vez de "ficou triste". Número inventado só quando for claramente da história, nunca com cara de dado científico.
7. **Crescer mudando, não gritando.** Quando a piada volta, muda o custo, o status ou a consequência. Repetir mais alto não conta.
8. **Imagem contra a fala.** Quando encaixar, o narrador diz algo contido enquanto a imagem mostra o tamanho do desastre. Não usar numa fala de ciência que a imagem precise provar.
9. **No máximo um arremate**, visual ou sonoro, no silêncio depois da piada, como a língua de sogra no 30.
10. **Comportamento reconhecível, levado longe demais.** Bom para tema de hábito: partir de algo que a pessoa já fez e talvez não conte, como ouvir o próprio áudio cinco vezes antes de mandar. Ela insiste na conclusão errada com total seriedade, e cada tentativa piora ou muda a situação. O público se reconhece pela atitude, não por gíria, meme ou referência que envelhece. Pode ser uma pessoa ou um personagem do corpo com atitude humana. Não ridicularizar aparência, doença ou sofrimento.
11. **Final por decisão absurda, mas coerente.** O personagem entende a explicação e, mesmo assim, toma uma decisão ridícula que combina com o que fez desde o começo: descobre que a voz gravada é mesmo a dele e passa a só digitar. A decisão não nega a ciência, não ensina nada perigoso e não é comentada pelo narrador. Depois dela vem só o convite de curtir e seguir.
12. **Dose por tipo de vídeo.** Ponto de partida para decidir, não cota:

| Tipo de vídeo | Dose sugerida |
|---|---|
| Hábito ou situação social | Alta: o humor pode conduzir a história, e a explicação fica limpa |
| Corpo que muda e volta ao normal | Alta, como no 24 |
| Explicação direta | Média: intervenções pontuais |
| Exame, remédio, pressão ou sinal de alerta | Baixa: humor só na situação, nunca na fala que orienta a pessoa |

**Onde o dono riu.** Anotar só o que ele disser; sem resposta, fica desconhecido. Não presumir que uma piada funcionou.

| Vídeo | O que funcionou para ele | Por que pode ter funcionado (hipótese) |
|---|---|---|
| 30 | Placa nova soprando a língua de sogra, com o som | Objeto já visto na festa, personagem sério, som no silêncio depois da queda |

**Ficou de fora:** trocadilho, zoação de alguém, palavrão, regra de três como fórmula, várias piadas em sequência, desejo e oposição obrigatórios em toda cena, três histórias alternativas por vídeo e os arquivos de controle das skills. Não combinam com o canal ou não cabem em 40 s.

### 3.5 Dado com tamanho (pedido do dono, 29/12/2026)

1. **Dizer quanto, não só para que lado.** Em vez de "rendeu mais", "rendeu cerca de 15% mais". Escolher um dado principal por vídeo, o que mais ajuda a pessoa a decidir.
2. **Fala e tela juntas.** O número aparece grande, no momento em que é dito, com a comparação desenhada na mesma proporção.
3. **Traduzir para a vida real** quando ajudar: "de 19 para 21 repetições" pode dizer mais do que a porcentagem.
4. **Número só da fonte.** Procurar o tamanho do efeito já na pesquisa. Se a conta for nossa, registrar em `fontes/afirmacoes.csv` os valores usados. Dizer de onde vale ("no supino", "em homens treinados") e, se for risco, dar também o valor absoluto.
5. **Sem número confiável, não inventar:** dizer que não se sabe quanto, ou escolher outro dado. Continua valendo a seção 3.2.
6. **Momento para salvar** (aprovado pelo dono, 29/12/2026; só vídeos novos). O dado prático fica grande na tela por cerca de 2 s, legível com o vídeo pausado e, quando houver conta, já com ela pronta: "70 kg × 1,6 = 112 g por dia". Algo na cena continua se mexendo enquanto isso. Se o tema não tiver número confiável, vale a instrução prática; não inventar conta.

Exemplo, vídeo 33: no supino de Miranda 2009, 21,3 repetições com 3 minutos e 18,6 com 1 minuto, cerca de 15% a mais (21,3 ÷ 18,6). A fala poderia ser: "No supino, descansar três minutos em vez de um rendeu cerca de 15% mais repetições."

### 3.6 Vídeo mais caótico, de vez em quando (pedido do dono, 29/12/2026)

Referência de quantidade: perto de 1 em cada 4 vídeos. Não é cota: se nenhum tema do lote pedir, não fazer. Referência de execução: o 24, do dedo enrugado.

**O que o 24 mostra (medido no vídeo final):** ele não corta mais que os outros. O plano médio é de 2,2 s, contra 2,1 s no 30 e no 33. Parece rápido porque cada frase curta traz uma consequência nova da mesma ideia errada (notícia, testamento, vizinho também velho, despedida), com rajadas de planos de menos de 1 s só em alguns pontos.

1. **Acelerar os acontecimentos, não a fala nem os cortes.** Uma premissa errada só, e cada cena aumenta a consequência dela.
2. **Cada surpresa é efeito da anterior.** Vale a trava 3.2 inteira. Se a ordem das cenas puder ser trocada sem estragar nada, é aleatório: reescrever.
3. **Frenagem antes da ciência.** A explicação vem mais calma, com uma informação por vez. O contraste também ajuda a piada.
4. **Pelo menos um respiro** depois do momento mais absurdo.
5. **Escolher pelo tema:** serve para situação que sai do controle, mal-entendido ou exagero. Não usar em exame, remédio, pressão ou sinal de alerta.
6. **Não repetir em seguida.** Anotar em `PAUTA_TEMAS.md` qual vídeo usou.

### 3.7 Abertura com antecipação (pedido do dono, 29/12/2026)

Recurso raro: começar por um trecho curto de algo que acontece mais adiante, voltar ao início e chegar de novo àquele ponto, agora com o contexto. Sem meta de quantidade; só quando a história ganha com isso.

**Usar quando** as três respostas forem sim:
- existe na história uma situação visual absurda ou intrigante, que levanta a pergunta "como chegou nisso?";
- o começo em ordem normal prenderia menos;
- dá para mostrar o trecho sem entregar a causa nem a melhor piada.

**Como fazer**
1. Trecho de 2 a 3 s, cortado antes do desfecho. A seção 2.1 continua valendo: tema dito cedo e causa escondida.
2. A volta no tempo precisa ficar clara na fala **e** na tela ("duas horas antes"). Só na imagem não basta.
3. Quando a história alcança o trecho, mostrar outro ângulo ou o que faltava. Repetir igual gasta tempo.
4. O sentido muda na segunda vez: o que parecia uma coisa se revela outra.
5. O trecho é verdadeiro: a cena acontece mesmo na história e não sugere perigo de saúde que não existe.
6. Conta no tempo total. Se a história passar do limite por causa disso, tirar.
7. No leitor cego, conferir se ele percebeu a volta no tempo. Se não percebeu, usar a ordem normal.

Pode ser combinada com a 3.6, mas não por padrão: as duas juntas pedem mais do público.

### 3.8 Espectador cego (em todos os vídeos, pedido do dono, 29/12/2026)

Um revisor em contexto novo, que não conhece o roteiro, o método nem a intenção, conta o que entendeu. O dono autorizou o uso de subagentes para isso em todos os vídeos. Perguntas prontas e comando: `ESPECTADOR_CEGO.md`.

1. **Antes da voz:** recebe só as falas. Uma rodada; a segunda só se algo bloquear (seção 0.2).
2. **Na prévia:** recebe a folha de quadros e a legenda com tempos. Uma rodada de correção, só nos trechos apontados. Depois, conferir o trecho mudado e os vizinhos. Outro revisor só se havia item que bloqueia ou se a história mudou.

**Bloqueia:** não consegue recontar a história; não sabe o que o personagem quer (quando há personagem com desejo); alguma cena com nota 0; a imagem contradiz a ciência; texto ou rosto coberto.
**Não bloqueia sozinho:** um "refazer" sem trecho confuso, piada que ele achou fraca, questão de gosto. No teste, um revisor mandou refazer o 30, que o dono aprovou.
**Acabou o limite e o problema continua:** entregar como "precisa do dono", com o trecho e a dúvida, e seguir o lote.
**O que ele não faz:** não ouve som e não decide se teve graça. Som continua com `trancos.py`, `primeira.py` e o ouvido do dono. Conferir também se o corte da voz entre cenas caiu na pausa certa: no piloto, duas palavras foram parar na cena seguinte.

### 3.9 Travas de ritmo e história (aprovadas pelo dono, 29/12/2026)

Motivo: o plano médio foi de 2,3 s (vídeos 34 a 55) para 4,6 s (prévias 71 a 85), e os 15 roteiros de 71 a 85 passaram de 40 s com uma justificativa de uma linha. Medições em `DIRECAO_PROXIMOS_VIDEOS.md`.

1. **Plano parado bloqueia o P3.** Se o `piso.py` der plano médio acima de 2,7 s, corrigir a imagem e medir de novo. Só passa sem correção com explicação por trecho em `logs/direcao.md`: segundo de início e fim, o que muda na tela ali e por que não cortar. Frase geral não vale.
2. **Teto de 40 s, sem exceção por justificativa** (dono, 29/12/2026: "os vídeos estão muito grandes mesmo, tente diminuir bastante"). Mirar 30 a 35 s: de 70 a 80 palavras no total, já com o convite de curtir e seguir (sem pergunta final). Limite: 90 palavras. Os de 71 a 85 tinham 130 a 150 e deram 57 a 65 s. Contar antes do P1; passou do limite, o roteiro volta e não vai para a voz.
   - **Como cortar:** um vídeo responde uma pergunta só, com um estudo, um número e uma dica. Sai a ideia inteira (segundo estudo, segunda ressalva, passo a passo longo, cena que repete), nunca as palavras que ligam as ideias.
   - A ressalva que muda a conclusão fica, em uma frase curta. Se a verdade não couber em 40 s, estreitar a pergunta ou dividir em dois vídeos.
   - `motivo_duracao` deixa de liberar roteiro novo acima de 40 s.
3. **O espectador cego aponta onde a história some.** Na prévia, ele diz em que segundos o personagem e o lugar da história saem da tela. Para cada trecho: trazer a história de volta ou explicar em `logs/direcao.md` por que a ciência pede a saída. Sem uma das duas coisas, não registrar o P3.

4. **Nenhum trecho de explicação passa de 4 s sem mudança visual** (aprovado pelo dono, 29/12/2026; só vídeos novos). A média da regra 1 não pega um trecho longo isolado. A mudança mostra algo novo: ação, corte, detalhe ou passo do mecanismo. Zoom ou som só para preencher não conta, e não há corte em intervalo fixo. Conferir à mão na prévia; o `piso.py` ainda não mede isso.

**Alcance das regras novas de 29/12/2026** (2.1 item 11, 3.5 item 6 e 3.9 item 4), por ordem do dono: valem só para vídeos cuja produção ainda não começou. Vídeo já em andamento, inclusive em sessão paralela, segue como está: não parar, não refazer e não bloquear portão por causa delas.

As regras 1 e 3 valem para todo vídeo ainda sem P3. Os já finalizados não são refeitos. **A regra 1 trava sozinha desde 29/12/2026** (`sistema/ritmo.py`): o P3 é recusado se o ritmo estiver parado e sem explicação. Formato em `logs/direcao.md`, uma linha por plano: `- 15.6 a 26.3 | muda: ... | motivo: ...`. As regras 2, 3 e 4 seguem manuais: quem registra o portão confere.

### 3.10 Câmera, animação e escolha da abordagem (pedido do dono, 29/12/2026)

Motivo: no 24, a cena define 53 posições de câmera; nos 14 vídeos mais recentes, de 6 a 25. Compressão do corpo e tremor de câmera, usados no 24, estavam em zero nos 14.

**Antes do roteiro, escolher a abordagem.** O que o espectador precisa perceber, e qual imagem mostra isso melhor? Opções: demonstração direta, comparação, investigação, cena cotidiana, visualização científica, cinema, narrativa curta, ou uma mistura. Personagem personificado é uma opção, não o padrão. Se a demonstração direta resolve, usar. Num lote, variar as abordagens.

**Antes da voz, marcar três destaques:** abertura, explicação principal e encerramento. O esforço de animação e a revisão artística vão para eles; o resto só é revisto com sinal concreto de problema.

**Câmera.** Contexto primeiro, close depois. Aproximar quando um detalhe importa; close para descoberta ou reação. Cada movimento responde "o que isto mostra?"; sem resposta, câmera parada. O mesmo avanço lento em todos os planos não conta como direção.

**Animação, com moderação:** pose e rosto exagerados, antecipação, compressão e expansão breves, linhas de velocidade, reação atrasada dos objetos, pausa antes da descoberta.

**Limite científico:** órgão, tecido, gráfico e mecanismo não se deformam por graça. A piada acontece no personagem ou no lugar, em plano separado do que ensina.

Nada disso é cota: humor, metáfora, close e deformação entram quando servem ao tema. A trava de plano parado (seção 3.9) continua valendo; a pausa cômica é curta, cerca de 0,3 a 0,5 s.

Peças: `ferramentas/cinema_comum.js` (seção 6).

### 3.11 Situação única à vista e revisão de vídeo pronto (sistemas energéticos, aprovado em 29/12/2026)

O dono achou "excelente". Não disse qual parte: o que segue é o que mudou entre o teste e a versão aprovada, para usar quando servir ao tema.

1. **Uma situação com começo, meio e fim mede o vídeo inteiro.** Ali foi um sprint de 30 s: a pergunta, a explicação, a resposta e a piada final são momentos dele.
2. **Dentro do corpo, a história continua à vista.** Uma janela pequena com a personagem em ação e o cronômetro andando evita que a ciência vire outra cena.
3. **Um medidor que volta.** A bateria de fosfocreatina esvazia na explicação, recarrega no descanso, acaba no sprint e recarrega no convite. Sem número medido, é esquema: não escrever porcentagem.
4. **Exercício se mostra com juntas.** Corpo inteiro, de perfil, com quadril, joelho e cotovelo dobrando. Se não dá para reconhecer o movimento sem som, corrigir antes de qualquer enfeite.
5. **A palavra dispara a ação.** Ela desaba quando a voz diz "cai".
6. **Conferir a ciência também no desenho herdado.** O teste mostrava 3 ATP por glicose na quebra rápida; o saldo é 2.

**Ao melhorar um vídeo pronto:** guardar as versões anteriores; aproveitar voz, roteiro e tempos; listar o que não se entende; reescrever a imagem dessas partes; uma folha de quadros, uma rodada de correção e o final. Voz nova só se ele pedir.

## 4. Passo a passo

1. Ler este arquivo e escolher tema, formato, visual, ritmo e som.
2. Ler as fontes. Escrever o roteiro e passar pela trava de coerência (seção 3.2) e, se houver personagem com desejo, pela 3.3. Depois, fazer o passe de humor (3.4) e reler a trava se o texto mudar. Passar as falas pelo leitor cego (3.8). Mirar 70 a 80 palavras, já com o convite final; limite de 90 (seção 3.9).
3. Validar, registrar os portões P1 (fontes) e P2 (roteiro e storyboard) com o que foi conferido, e gerar a voz uma vez. O gerador recusa roteiro bloqueado.
4. Dividir em 15 a 20 planos presos às palavras. Cada plano mostra uma ação diferente. Para cada um, decidir a câmera e o motivo dela (seção 3.10).
5. Olhar folhas de quadros pequenos e corrigir tudo de uma vez.
6. Fazer efeitos e trilha próprios.
7. Ver a prévia inteira em folhas com legenda. Conferir três quadros em tamanho real. Passar pelo espectador cego (3.8), corrigir o trecho apontado, rodar `ferramentas/piso.py VIDEO`, conferir as travas da seção 3.9 e só então registrar o P3.
8. Final, conferência técnica e entrega na pasta do vídeo.
9. Atualizar a tabela acima, a lista de peças e os aprendizados.

## 5. O que conferir em cada plano

- O rosto aparece inteiro e nada passa na frente dos olhos.
- A legenda não cobre boca nem etiqueta.
- A piada escrita na cena dá para ler no celular.
- Quem corre ou escorrega continua dentro do quadro.
- O plano não fica vazio depois da ação: o personagem volta ou reage.
- Lugar escuro ainda mostra bem os personagens.

- **O começo de cada fala se ouve inteiro.** No 24, o início de "Os dez se reuniram" saiu difícil de ouvir. Antes do final, medir com `primeira.py` (seção 6) e baixar ou atrasar o som que entra junto. No lote 25 a 27, 10 das 24 cenas começavam baixas.

## 6. Peças prontas (`projeto/sistema/`)

- `palco.js`: luz, sombra, desfoque, contorno, câmera, água, poeira.
- `boneco.js`: dedo, polegar e dedão articulados, com rosto, mãos, passos, roupas e acessórios. Serve de base para outras partes do corpo.
- `elenco.js`: outros personagens com o mesmo rosto e corpo articulado: globo ocular, pálpebra, comprimido, neurônio, relógio, prato, azeitona, cotovelo, salada e pudim. Acessórios: chapéu, sobretudo, lupa, mapa, algemas, coroa, faixa, medalha, jaleco, mala, placa. Também tem `plano()` para dividir a história em planos, `LONGE` para afastar todas as câmeras de uma vez, `faixaCapa()` e cômodo, porta, vela, ventilador e olho em 3D.
- `historia.py`: textos do episódio em formato curto. `sons_base.py`: 12 efeitos comuns e cinco climas de trilha.
- `primeira.py corrigir PASTA` sobe até 6 dB a primeira palavra baixa, sem gerar voz de novo; `primeira.py medir PASTA` confere na prévia.
- `ferramentas/folha2d.sh VIDEO COLUNAS t1,t2,...`: folha de quadros soltos. `ferramentas/fecha.sh VIDEO PASTA`: final, conferência e entrega; não registra portões.
- `lugares3d.js`: piscina, palmeira, guarda-sol, espreguiçadeira, pato, moldura, abajur, cadeira, anel, etiquetas, regulador de luz.
- `videos/2026-12_comprimido_dor/cenas/cena.js`: exemplo mais novo, com 18 planos em seis lugares, letreiro, esteira e túnel de sangue.
- `videos/2026-12_dedo_envelheceu/cenas/cena.js`: exemplo com 19 planos em cinco lugares, incluindo corte do dedo por dentro.
- `videos/2026-12_dedo_envelheceu/audio/faz_sons.py`: 21 efeitos e trilha que segue a história.
- Para usar esta base, a primeira linha de `cena.js` precisa conter a palavra `palco`.

- **Peças do 28 em diante:** `elenco2.js` tem frasco, raio, gota, placa, onda, escova, fio, sangue, coxinha, doze, oito, coracao e nuvem. `lugares3d.js` ganhou `neon3d`, `placaP`, `cenario`, `balao` (pensamento) e `ondasSobe` (calor, vapor). Em `videos/2026-12_protetor_solar/cenas/cena.js` há tapete vermelho, laboratório com medidor de barras e poça que leva o personagem. Em `videos/2026-12_suor_demitido/cenas/cena.js` há poro, pele por dentro com glândula e nervo, hipotálamo (`hipo`), óculos escuros na gota, planeta no balão e ilha vista do alto. Em `videos/2026-12_placa_inquilina/cenas/cena.js` há sala em cima do dente, rua de dentes com vão, envelopes caindo, micróbios em gel, medidor de tubo, pessoas (`gente`, com bochecha que enche), festa com confete, touca, guarda-chuva, língua de sogra, letreiro que vira e óculos que descem.

- **Peças do 33:** em `videos/2026-12_descanso_series/cenas/cena.js` há pessoa de corpo inteiro (`atleta`, com quatro cortes de cabelo, máscara de dormir e relógio de pulso), bíceps, halter na mão e no chão, painel digital que muda de texto, academia, bateria de energia e alvo com flecha.

- **Do 34 em diante:** a cena é escrita em `cenas/fonte.js`; `ferramentas/junta.sh VIDEO` junta com `pecas_comuns.js` (gente, atleta, cérebro, ouvido, bíceps, laudo, carimbo, bolha de fala) e gera `cena.js`. `prova.sh VIDEO` faz a prévia e todas as conferências. O 34 tem língua, capsaicina, pimenta, caixa de leite, proteína, boca por dentro, jarra, balde e caminhão-pipa. O 35 tem cadeira, pessoa sentada, coxa, cubo de açúcar, placa de patrimônio, escritório e vaso sanguíneo. O 36 tem saliva com vassoura, bactérias (bacilo e coco), chapéu de festa, boca por dentro com luz de festa e sanduíche. O 37 tem despertador de gravata, contrato, cientistas de jaleco e fila de camas. O 38 tem cotonete, cera, tímpano, orelha gigante e corredor com esteira.

- **Peças do 42 ao 55** (em `cenas/fonte.js` de cada pasta): sirene, cone e camundongo (42); fibra, vasos, balança e porta (44); os irmãos Tamanho e Força, mesa, panela, cardápio, barra e colher (45); panturrilha, dedão e mesa de reunião (46); esteira-monstro, prancheta, relógio e pista de salto (47); cápsula, vírus, bactéria e nariz com porta (48); pote de creatina, gota, rim, urna e gaiola de agachamento (49); halter, máquina, rua de faroeste e bota (50); cubo de açúcar com chapéu, ônibus, hotel com portas, bicicleta e sofá (51); glúteo, coxa, prédio com elevador, calendário e xícara (52); bactéria de spa, mão em concha, torneira, quadro de cem pontos e mão gigante (53); guichê, catraca, carros, balança de pratos e cruzadinha (54); bíceps e tríceps com crachá, relógio de ponto, ampulheta e barra com discos que caem (55).
- **Peças do 56 ao 65** (em `cenas/fonte.js` de cada pasta): folhas de exercício e perna com placa de medição (56); flúor, onda com dentes, rede e escola (57); tartaruga, coelho, guarda de trânsito, carros e paraquedas (58); creme de bigode, mesa de gala e placar (59); dias da semana, carteiras, pódio e confete (60); elástico, gaveta com grades e julgamento (61); celular com ligação, mesa de atendentes e relógio (62); boneco de perfil que agacha com joelho e quadril calculados (`PERF`), joelho, quadril e tênis (63); nariz que incha, frasco de spray, soro, calendário de 30 dias, bula e envelope (64); escada com corrimão (`esc`), alpinista, barraca, vizinha, cachorro, pulmão e bicicleta (65).
- **Peças do 66 ao 85** (em `cenas/fonte.js` de cada pasta): agachamento de perfil (`PERF`) e rosca de perfil; pedreiros do reino (74); cabine, piloto e mapa de rota (76); palco de namoro e coxa com músculos destacados (77); intestino com porta (78); púlpitos, balança e urna (79); loja, relógios e caixa (80); mesa e cadeira flexora, recepção de hotel (81); palco de mágica (82); rádio (83); sofá de terapia, ovo em corte e frigideira (84); puxada, remada e RH (85). Cenários refeitos que servem de modelo para a seção 3.9: cofre e caixa de banco com pilhas (73), dois quartos em corte com fita métrica (81), mesa de som com medidores e cartas (83), sala do ponto com cartões (85).
- **Câmera e desenho animado (29/12/2026):** `ferramentas/cinema_comum.js`; juntar com `ferramentas/junta_cine.sh VIDEO` no lugar de `junta.sh`. Tem `amassa` e `batida` (compressão), `salta` (abaixa, estica, cai), `arranca` (recua antes de sair), `arrasto` (inclina ao correr), `sobra` (balanço que continua), `segura` (pausa), `aproxima`, `corte`, `chicote` e `tranco` (câmera), `corridas` e `foco_` (linhas).
- **Atleta de perfil articulada (29/12/2026):** `ferramentas/pecas_perfil.js`; juntar com `ferramentas/junta_cine.sh VIDEO pecas_perfil`. Tem corrida com cansaço de 0 a 1, levantamento terra, pose livre (largada, queda, deitada), cronômetro, bateria, medidor de ponteiro, janela redonda com a corredora e moléculas (ADP, ATP, fosfocreatina, glicose).
- **Sons:** `sistema/sons_extra.py` traz tudo de `sons_base` mais igual, certo, pop, halter, sobe, desce, tique, passos, porta, dim, corda, tecla e marimba.
- **Sons cômicos (29/12/2026):** `sistema/sons_comicos.py` traz tudo de `sons_extra` mais 35 efeitos exagerados, feitos por código: plateia, tosse no silêncio, grito abafado, elástico, apito de queda, balão que foge, suspense de novela, órgão, rufo que não entrega nada, fanfarra murcha, violino triste, buzina de erro, galinha, cabra. Lista, momento de uso e volume sugerido em `amostras_sons/lista.csv`. **O dono ainda não ouviu:** depois da escuta, anotar aqui quais ficam.
  - Usar de 2 a 4 por vídeo, cada um com causa visível na cena. O contraste faz a graça: som enorme para coisa pequena, ou silêncio onde se esperava som.
  - Entra depois da palavra, nunca em cima. Não repetir o mesmo som cômico em vídeos seguidos.
  - Em aviso de saúde ou orientação de segurança, nenhum som cômico.

## 7. Próximo vídeo: o que melhorar

- **Continuidade planejada no storyboard (prioridade do lote depois do 91).** Escrever para cada corte: lugar, momento e o gesto que puxa o próximo. No 89 e no 91 isso só foi resolvido na prévia, e custou refazer uma final.
- **70 a 80 palavras com o convite final, nunca mais de 90 (seção 3.9).** O 25 (91 palavras) e o 27 (83) deram 40 s; o 26 (82) deu 37 s. O 28 (109, aprovado assim pelo dono) deu 47 s.
- Primeira frase com o tema antes de 1,5 s.
- Primeira palavra da cena com som forte ("Chegou", "Dissolvido"). "O", "A" e "Os" quase somem na voz.
- Efeito longo não pode atravessar para a cena seguinte: ele cobre o começo da próxima fala.
- Quando couber, a teoria errada do personagem é o mito em que o público acredita, e a explicação desfaz o mito.
- Investigação e detetive já apareceram no 25, no 26 e no 27. **Não usar no próximo lote.**
- Reaproveitar personagem só com papel novo; cada vídeo pede pelo menos um que ainda não existe.

## 8. Decisões sobre a pesquisa de conteúdo e crescimento (28/12/2026)

**Usar já**
- Abertura com o problema em andamento (seção 2.1).
- Mito popular como teoria errada do personagem, quando o tema permitir. É uma opção de formato, não regra.
- Um detalhe recorrente que ninguém explica. Escolha: **o pato** aparece em algum canto dos próximos vídeos.
- Pergunta de experiência pessoal no comentário fixado.
- Anotar por vídeo: público aos 3 s, tempo médio, compartilhamentos e salvamentos por mil visualizações. Ler depois de 72 h.

**Testar depois, uma mudança por vez**
- Duas aberturas do mesmo vídeo. O 24 já tem as duas prontas.
- História de 61 a 75 s, só quando a conta estiver perto dos 10 mil seguidores exigidos pelo programa de recompensas do TikTok. Hoje, alongar só aumentaria o risco de saída.
- Votação do próximo personagem nos comentários.

**Não usar**
- Remotion, Rive ou outro programa de boneco: a nossa base já faz isso e foi aprovada.
- Frase fixa de série na abertura: ocupa justamente os segundos mais caros.
- Carimbo final e escala de pânico em todo vídeo: viram fórmula. Podem aparecer uma vez, se a história pedir.
- Vídeo gerado por IA para o protagonista.
- Mais vídeos por semana à custa da qualidade. No estudo do Buffer, a mediana fica perto de 500 visualizações em qualquer frequência; só os vídeos de pico crescem.

**Correções à pesquisa**
- "Quem fica, fica até o fim" não bate com a curva do vídeo 1: de 40% para 15%, mais da metade de quem passou da abertura também saiu.
- Os percentuais da OpusClip não têm método publicado. Não usar como meta.
- Trial Reels tem exigência mínima de conta, e os guias divergem sobre o número de seguidores. Conferir no app.

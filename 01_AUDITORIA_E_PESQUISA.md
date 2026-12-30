# Auditoria e pesquisa: vídeos curtos de saúde e ciência

Data: 27/12/2026. Todos os links foram acessados nesta data. Entregáveis A (diagnóstico), B (pesquisa), C (plano) e F (evolução). O processo está em [02_SISTEMA_DE_PRODUCAO.md](02_SISTEMA_DE_PRODUCAO.md) e o prompt em [PROMPT_PRODUCAO.md](PROMPT_PRODUCAO.md).

> **Atualização de 27/12/2026:** este relatório retrata o estado **antes** da instalação. As melhorias E1 a E7, E9, I2, I5 e I7 já foram implementadas em `a raiz do repositório`; a I3 tem os materiais prontos. Seguem abertas a E8 (sua escuta) e as que dependem de vídeos publicados.

## Resumo

1. **A produção técnica funciona.** Existem 16 vídeos completos, um motor 3D reaproveitável e render que retoma após falha. Não há motivo para reconstruir.
2. **O conteúdo está fora do novo canal.** Os 18 temas são objetos e máquinas (elevador, zíper, semáforo). Nenhum é de saúde.
3. **O prompt anterior premiava quantidade.** O resultado é uma fórmula repetida: 18 de 18 episódios têm seis cenas e terminam com a mesma pergunta ("O que eu abro agora?").
4. **A voz Ludo está confirmada.** O id é `en-us-ludo`. O catálogo a marca como inglês dos EUA, mas você testou com o seu perfil no `style` e aprovou o resultado em português.
5. **A troca de voz tem uma armadilha técnica, já com solução testada.** As animações dependem do tempo de cada palavra, que a documentação do Google não oferece. O tempo pode ser recuperado com a Kokoro que você já tem.
6. **A maior oportunidade observada** é partir de situações e crenças que o público já conhece ("comeu e pulou na piscina"), e não do nome do órgão ou da doença.

**Como ler as evidências:** A = forte ou regra oficial · B = moderada · C = observação de vídeos reais · D = relato de profissionais · E = hipótese a testar · F = mito ou sem sustentação.

---

# A. Diagnóstico do sistema atual

## A1. O que existe

| Componente | Onde | Estado |
|---|---|---|
| Pasta desta sessão | `Projetos\Lume_explica` | Estava vazia |
| Planejamento e análises de referência | `Projetos\Videos_3D` | Completo, sobre objetos e máquinas |
| Motor de produção | `D:\Videos_3D_Producao\sistema` | Funciona (`base.py`, `fluidos.py`, `voz.py`, `tempo.py`, `montar.py` e scripts de fila) |
| Blender 5.2.5, FFmpeg 9.1, Kokoro com Python 3.12 | `D:\Videos_3D_Producao\ferramentas` | Portáteis e funcionais |
| Vídeos prontos | `D:\Videos_3D_Producao\FINAIS` | 16, de 37 a 45 s |
| Vídeos preparados sem render | `videos\17_…` e `18_…` | Na fila, com `PARAR` ativo |
| `CLAUDE.md`, `AGENTS.md`, README, Git | — | Não existem neste projeto |
| `a raiz do repositório` | — | Ainda não existe |
| Integração com Gemini/Ludo | — | Não existe no código, nas configurações nem no histórico recuperado |

O prompt original recuperado é a "MISSÃO: PRODUÇÃO CONTÍNUA E AUTÔNOMA DE VÍDEOS 3D", de 24/12/2026. Não encontrei nenhum prompt anterior específico de saúde.

## A2. O que já funciona e deve ficar

- **Animação presa à palavra falada.** O código pede "quando disser *coração*, faça isto"; se a voz mudar, tudo se reajusta.
- **Render por quadro e por cena.** Interrupções não perdem trabalho, e dá para refazer só uma cena.
- **Texto fora do 3D.** Corrigir uma legenda não exige novo render.
- **Personagem articulada**, com expressões e braços, e direção visual que você aprovou.
- **Líquidos e fluxos em corte** (`fluidos.py`): servem diretamente para sangue, ar, digestão e urina.
- **Sons e trilha gerados por código**, sem risco de direitos autorais.
- **Verificação técnica automática** de formato, quadros, volume, tela preta e imagem congelada.

## A3. Problemas comprovados

| # | Problema | Evidência | Consequência |
|---|---|---|---|
| 1 | Tema fora do canal | 18 de 18 episódios | Nada pronto serve para publicar neste canal |
| 2 | Fórmula idêntica | 6 cenas em 18/18; convite final equivalente em 18/18 | Previsível; aproxima-se do que o YouTube chama de produção em massa |
| 3 | Personagem de olhos fechados no primeiro quadro | `base.py:208-212`: a piscada começa em t=0; visível na abertura de pelo menos cinco vídeos | Pior quadro possível para capa e para parar a rolagem. O mesmo vale para o início de cada cena que usa essa função |
| 4 | Primeiro quadro sem promessa | Nenhuma das 16 aberturas tem texto no quadro 0; a legenda entra em ~0,17 s | Sem som, a abertura não diz do que se trata |
| 5 | Títulos encostados nas bordas | `montar.py`: caixas de até ~1.000 px dos 1.080, centradas em y=220 | Invadem margens de interface publicadas para TikTok e Reels |
| 6 | Sem arquivo SRT | 0 arquivos `.srt` | Exigência sua não atendida |
| 7 | Fontes por vídeo, não por afirmação | `fontes.md` é uma lista de links | Não dá para auditar cada frase; inaceitável em saúde |
| 8 | Ninguém ouviu nem aprovou os vídeos | `RELATORIO.md`: avaliação humana pendente em todos | Voz, pronúncia, música e ritmo são desconhecidos |
| 9 | Sem registro de publicação e métricas | Não há arquivo algum | O sistema não aprende |
| 10 | Produção depende da pasta `Testes` | `base.py:20-31` lê `Testes\imagem_modelo.py` | Limpar "testes" quebraria todos os vídeos |
| 11 | Caminhos fixos em cinco scripts `.sh` | `v.sh`, `fila.sh`, `folhas.sh`, `confere.sh`, `relatorio.sh` | Copiar para `a raiz do repositório` sem ajuste continuaria gravando no lugar antigo |
| 12 | Fila pode pegar o mesmo vídeo duas vezes | `fila.sh` não confere se a troca de estado deu certo | Trabalho duplicado quando há dois processos |
| 13 | Sem histórico de versões | Não é Git; há cópias manuais como `base_antes.py` | Difícil desfazer mudanças |
| 14 | **C: com 999 MB livres** de 238 GB | Medido hoje; D: tem 434 GB | Risco para o Windows e para qualquer programa que grave no C: |
| 15 | Quadros ocupam 39,4 GB | ~2,5 GB por vídeo | ~170 vídeos esgotariam o D: |

**Desempenho medido:** 17.924 quadros, média de 2,4 s cada com dois processos simultâneos, cerca de 1,2 s efetivo. Um vídeo de 30 s leva perto de 18 min nesse ritmo, se as cenas forem parecidas.

## A4. Problemas prováveis, ainda não comprovados

- **Narração sintética sem expressividade:** ninguém avaliou, e eu não consigo ouvir áudio.
- **Duração acima do ideal para o tema:** 37 a 45 s para uma única ideia. Depende de teste.
- **Low-poly facetado em órgãos:** bom para objetos, mas pode sugerir formas anatômicas erradas.
- **Personagem parecida com a de outros canais em 3D "boneco":** esse visual já é comum no nicho (B2).
- **Rostos ou legendas cobertos pela interface:** as margens publicadas divergem; só o aplicativo confirma.

Não reverifiquei as afirmações dos 16 vídeos antigos, porque estão fora do novo canal.

## A5. Riscos científicos

O sistema atual não distingue estudo em humanos de estudo em animais, não registra tamanho de efeito nem grau de certeza e não tem etapa que bloqueie um vídeo por erro. Também não há fonte de anatomia: os modelos são desenhados por código, o que funciona para um zíper, mas não garante a posição de um órgão.

## A6. Auditoria do prompt original

| Decisão | Destino | Por quê |
|---|---|---|
| Fluxo completo por vídeo, cenas independentes, reaproveitamento | **Preservar** | Comprovadamente funciona |
| Ferramentas e arquivos no D:, nada publicado sozinho | **Preservar** | Ainda mais importante com o C: cheio |
| Registrar que falta avaliação humana | **Preservar e reforçar** | Vira etapa obrigatória, não observação |
| 1080×1920, 30 fps, H.264 | **Preservar** | Compatível com as três redes |
| "Gancho interessante", "narração natural", "composição profissional" | **Aprimorar** | Sem critério, tudo é aprovado |
| "Precisão factual, com fontes registradas" | **Aprimorar** | Passa a ser uma tabela por afirmação |
| "Registre o problema e avance" | **Aprimorar** | Erro científico, voz errada e anatomia incorreta agora bloqueiam |
| Duração "aproximada do piloto" | **Substituir** | Cada roteiro define a sua |
| "Maior número possível de vídeos", "sem pesquisa repetida nem documentação excessiva" | **Remover** | Causa direta da fórmula repetida |
| Voz `pm_santa` | **Substituir por Ludo** | Decisão sua, condicionada à verificação. A Kokoro fica só como referência de tempo |
| Temas livres | **Substituir** | Somente saúde, corpo humano e ciência aplicada à saúde |

---

# B. Relatório de pesquisa

## B1. O que observei diretamente

Abri os vídeos no player e examinei 16 quadros de cada um, com mais quadros nos primeiros 8 s. **Não ouvi o áudio.** Visualizações são as exibidas pelo YouTube em 27/12/2026. A amostra é pequena e escolhida por busca: revela padrões, não causas.

| Vídeo | Duração | Visualizações | Abertura observada |
|---|---|---|---|
| [Comprimido engolido](https://www.youtube.com/shorts/mG-F2ESd-Nk), Hardi_LLC | 20 s | 7,9 mi em ~3 meses | Corte da cabeça, comprimido já na boca. Um processo contínuo, sem legenda na tela |
| [Comeu e pulou na piscina](https://www.youtube.com/shorts/NvNFT9hXRjU), Xeretoscópio | 34 s | 508 mil | Pulo no ar, mãe em pânico e título curto já no quadro 0 |
| [Espinha de peixe no pescoço](https://www.youtube.com/shorts/ntqq5_-yrfI) | 44 s | 441 mil em 3 dias | Curativo no pescoço; em 2 s ele sai e revela a ponta |
| [Nariz sangrando](https://www.youtube.com/shorts/oFQug2nNRO8), Xeretoscópio | 34 s | 71 mil em 2 dias | Cena doméstica com título fixo; um "X" nega a crença aos 3 s |
| [Engolido vivo](https://www.youtube.com/shorts/ElrX2jMffFw) | 20 s | 39 mil em 3 dias | Personagem minúsculo diante de uma boca aberta |
| [Músculos do pé](https://www.youtube.com/shorts/VO8FydO8LsU), Institute of Human Anatomy | 83 s | 146 mil | Peça anatômica real em primeiro plano |
| [E se você nunca dormisse?](https://www.youtube.com/shorts/hiIIGMeMEuE), Kurzgesagt | 70 s | 3,2 mi | Rosto exausto e a pergunta em letras grandes por ~3 s |
| [Nunca segure o espirro](https://www.youtube.com/shorts/a5jDdhVtM38), Xeretoscópio | 65 s | 2,1 mil | Boa abertura, mas o meio vira "passo 3, passo 4…" |

**Padrões recorrentes (C):**

1. O problema já está acontecendo no primeiro quadro. Não há apresentação.
2. A câmera entra no corpo cedo, entre 5 e 8 s nos vídeos de história.
3. O corpo por dentro alterna com a pessoa por fora, o que mantém o "comigo também acontece".
4. Em cinco dos oito, o último quadro retorna ao primeiro ou quase, permitindo recomeço contínuo.
5. Nos vídeos virais do Xeretoscópio, o convite é para mandar a alguém específico ("Sua mãe mandava esperar? Manda pra ela!").

## B2. O que aprender com cada canal

| Canal | O que os dados mostram | Aplicar | Não copiar |
|---|---|---|---|
| **[Xeretoscópio](https://www.youtube.com/@Xeretosc%C3%B3pio/shorts)** (3,01 mil inscritos, 28 Shorts) | Mediana de ~2 mil e oito vídeos acima de 20 mil. Dos oito, cinco são de piscina ou mar | Crença de família + situação + estação do ano; frase para encaminhar | "NUNCA" e "olha o que aconteceu" em série: medo e clickbait |
| **[Plano Sagital](https://www.youtube.com/@planosagitalbr/videos)** (27,3 mil inscritos, 19 vídeos em ~2 meses) | "Como o coração funciona": 742 mil; digestão: 655 mil; stent (2min28): 390 mil. Vídeos sobre Mounjaro: 4 a 7 mil | Há demanda em português por processo explicado do começo ao fim. É o concorrente direto mais forte | O formato longo como ponto de partida |
| **[Institute of Human Anatomy](https://www.youtube.com/@theanatomylab)** (8,98 mi) | Mostra o objeto real e só depois dá o nome | Mostrar antes de nomear; apontar uma estrutura por vez | Depende de peças reais. Não simular algo que pareça real |
| **[Nucleus Medical Media](https://www.youtube.com/@nucleusmedicalmedia/shorts)** (6,91 mi) | "Primeiro estágio do parto": 21 mi; definições de tipos de vacina: 46 a 164 mil | Processo físico visível supera definição | Tom de material hospitalar |
| **[Animated Biomedical](https://www.youtube.com/@AnimatedBiomedical)** (62,3 mil) | Produtora de animação médica | Referência de acabamento. Não examinei vídeos específicos | — |
| **[Kurzgesagt](https://www.youtube.com/@kurzgesagt/shorts)** (25,9 mi) | Uma pergunta, uma metáfora visual forte, cores próprias por ideia | Metáfora consistente e cor com função | Escala de equipe e de público incomparável |

**Sono e cérebro com título genérico estão saturados.** Em 24 resultados da busca, várias versões de "o que seu cérebro faz enquanto você dorme" tinham menos de 1,5 mil visualizações. É preciso um ângulo específico.

**Visualização não é seguidor (C, fraca).** O Xeretoscópio tem ~3 inscritos por mil visualizações somadas; o Plano Sagital, ~8. Os formatos são diferentes e os inscritos podem ter outras origens. A hipótese a testar é que uma promessa editorial clara e séries convertem mais do que picos isolados.

**Como canais menores competem:** os picos do Xeretoscópio usam bonecos simples, sem realismo. O que sustenta esses vídeos é situação imediata, leitura clara e uma ideia só. Já o do comprimido se apoia em render anatômico detalhado, mais caro de igualar.

## B3. Retenção: o que é regra, evidência ou mito

| Achado | Força | Fonte e limite | Aplicação |
|---|---|---|---|
| Instagram: tempo assistido, curtidas e envios são os três sinais principais; envios pesam mais para quem não segue | A (declaração do Instagram, via imprensa) | [Social Media Today, 22/01/2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-for-2025/738034/) | Cada vídeo precisa de um motivo para ser enviado |
| YouTube: não existe duração ideal; o sistema busca satisfação do espectador | A | [Ajuda do YouTube](https://support.google.com/youtube/answer/16559651) e [recomendações](https://support.google.com/youtube/answer/16533387), sem data | Duração definida pelo conteúdo |
| YouTube: desde 31/03/2025, a visualização conta ao iniciar; "engaged views" mostra quem continuou | A | [Ajuda do YouTube](https://support.google.com/youtube/answer/10059070) | Não comparar visualizações entre redes |
| TikTok: evita sequências parecidas e desqualifica conteúdo reaproveitado sem novidade | A | [Recomendação](https://www.tiktok.com/transparency/recommendation-system/) e [diretrizes, vigentes desde 24/09/2026](https://www.tiktok.com/community-guidelines/en/integrity-authenticity) | Variar formato e som |
| Humor associado a +30% de envios e +27% de curtidas por dia; sem efeito claro em visualizações | B | [Bunquin, 2025](https://scholarsbank.uoregon.edu/bitstreams/088eb9ba-85fb-41a9-a039-89ed688295c2/download): 1.025 vídeos de ciência no TikTok. Associação, criadores já grandes | Humor de situação, nunca sobre doença |
| Formatos narrativos próprios da rede: +51% de visualizações por dia | B | Mesmo estudo | Contar uma situação, não dar uma aula |
| Convidar o público a participar: nenhum efeito detectado | B | Mesmo estudo (visualizações: B=0,02; erro 0,11) | Retirar o convite fixo do final |
| Pergunta no título, trama e emoção de maior intensidade aparecem ligadas a mais visualizações; legendas também | B | [Revisão de 28 estudos, JCOM 2025](https://jcom.sissa.it/article/pubid/JCOM_2403_2025_V01/). Estudos isolados, sem efeito combinado | Tensão narrativa com conclusão honesta |
| Detalhe decorativo prejudica o aprendizado; destacar o essencial ajuda | B | Mayer: medianas de 0,86 e 0,70 ([capítulo](https://cambridge.org/core/books/cambridge-handbook-of-multimedia-learning/principles-for-reducing-extraneous-processing-in-multimedia-learning/F29A19FCD34C542806F736E0661C05F5), lido por resumo). Contexto de ensino | Um destaque por vez; cortar enfeites |
| Shorts de 11 a 20 s têm a maior mediana de visualizações (901, contra 347 em 31–45 s) | C/D | [quso.ai, 06/2026](https://quso.ai/research/youtube-shorts-length): 108 mil Shorts, sem controlar tema ou canal; empresa vende cortes | Hipótese: a primeira leva deve incluir versões curtas |
| Fim que emenda no começo aumenta reassistência | E | Observado em vários vídeos; efeito não isolado | Testar |
| "Corte a cada 2 segundos", "todo vídeo deve ter 30 s", percentuais secretos de retenção | F | Nenhuma fonte oficial | Ignorar |

Só 1 em cada 3 vídeos do estudo de Bunquin tinha música, sem efeito detectado: ela é apoio, não motor.

## B4. Regras das plataformas que afetam este projeto

| Tema | Regra | Consequência |
|---|---|---|
| **Voz de IA no Instagram** | Áudio realista criado por IA e **não divulgado** está entre os conteúdos que evitam recomendar ([Ajuda](https://help.instagram.com/313829416281232)) | Usar o rótulo de IA |
| **Voz de IA no TikTok** | Áudio e imagem realistas gerados por IA exigem rótulo ([Suporte](https://www.tiktok.com/support/faq_detail?id=7636670084747893268)) | Usar o rótulo |
| **IA no YouTube** | Conteúdo claramente animado não exige aviso, e avisar não limita alcance nem receita ([Ajuda](https://support.google.com/youtube/answer/14328491)) | Avisar na descrição por transparência |
| **Produção em massa no YouTube** | Modelo genérico sem contribuição própria não monetiza ([Políticas](https://support.google.com/youtube/answer/1311392)) | A fórmula idêntica dos 18 episódios é um risco |
| **"Médico" de IA no YouTube** | Personagem de IA que se apresenta como especialista e dá conselho de saúde não monetiza (mesma página) | A personagem nunca é médica nem aconselha |
| **Desinformação médica** | YouTube remove conteúdo que contradiga autoridades de saúde com risco grave ([Política](https://support.google.com/youtube/answer/13813322)) | Conferir Ministério da Saúde e OMS |
| **Temas sensíveis no Instagram** | Emagrecimento, cirurgia plástica, transtornos alimentares, autolesão e promoção de medicamentos têm recomendação restrita | Pautas de risco alto |
| **Marca-d'água, borda, baixa resolução, Reel mudo ou majoritariamente texto** | Menos visibilidade ([Instagram, 2023](https://about.instagram.com/blog/announcements/instagram-ranking-explained/)) | Master limpo |
| **Selo de fonte de saúde no YouTube** | Brasil incluído, mas exige profissional licenciado supervisionando e volume mínimo ([Ajuda](https://support.google.com/youtube/answer/12796915)) | Evolução futura |
| **Medicamentos no Brasil** | A RDC 96/2008 da Anvisa trata de propaganda, e parte dela foi [questionada no STJ em 2024](https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/2024/26082024-Para-Primeira-Turma--Anvisa-extrapolou-sua-competencia-ao-criar-regras-sobre-propaganda-de-remedios.aspx) | Explicar princípio ativo e mecanismo, sem promover marca. Conteúdo patrocinado exige orientação jurídica |

**Zonas seguras:** não há medida oficial única. A Meta manda conferir a grade no próprio Gerenciador e pede 40% livres embaixo **apenas em anúncios com rótulos** ([Ajuda](https://www.facebook.com/business/help/980593475366490)). Guias de terceiros divergem. O prompt adota uma área conservadora, a confirmar com um rascunho em cada aplicativo.

## B5. Voz Ludo e Gemini TTS

| Pergunta | Resposta | Situação |
|---|---|---|
| Ludo está no catálogo? | Não está entre as 30 vozes da [documentação](https://aistudio.google.com/docs/speech-generation). Há outras 2.000+ na biblioteca estendida. [Um usuário relatou](https://discuss.ai.google.dev/t/does-google-ai-pro-cover-gemini-3-8-flash-tts-ludo-voice-without-additional-api-billing/191374) usar "LUDO" em japonês com o Gemini 3.8 Flash TTS (22/10/2026) | **Confirmado com a sua chave em 27/12/2026** |
| Identificador exato e idioma | `en-us-ludo`, inglês dos EUA, masculina, grave. Há 107 vozes marcadas como pt-BR | Confirmado |
| Acessível pela API? | Vozes da biblioteca são usadas pela API | Ludo aparece na consulta à API; geração pela API ainda não testada neste projeto |
| Português brasileiro | "Português" é suportado e a biblioteca tem vozes regionais brasileiras | Confirmado para o modelo |
| Modelo | `gemini-3.8-flash-tts`, na versão `v1beta` | Confirmado |
| Preço | Gratuito no plano sem cobrança. Pago: US$ 9 por milhão de tokens de áudio até 31/12/2026 e US$ 18 a partir de 01/01/2027 ([preços](https://aistudio.google.com/docs/pricing)). Um áudio de 40 s custaria cerca de US$ 0,02 em 2027 | Confirmado |
| Precisa de faturamento? | Não para o plano gratuito | Confirmado |
| Limite gratuito | O Google não publica. Usuários relatam 10 pedidos por dia e 3 por minuto desde [novembro de 2026](https://discuss.ai.google.dev/t/ai-studio-generate-speech-gemini-tts-11-3/198051); antes, [100 por dia](https://note.com/ebibibi/n/nc42becd7e7de?hl=en) | Relato (D): conferir no seu painel |
| Privacidade | No plano gratuito, textos e áudios podem ser usados pelo Google e lidos por revisores ([termos](https://aistudio.google.com/docs/terms)) | Não enviar dados pessoais |
| Restrições de uso | 18 anos ou mais; proibido usar para prática clínica ou aconselhamento médico | Compatível com canal educativo |

**Duas consequências para o projeto:**

1. **Seu perfil vai no `style` de todos os pedidos, sem alteração.** É ele que leva a Ludo ao português brasileiro. O Google avisa que perfis longos podem fazer a voz mudar entre gerações; por isso, cada vídeo é narrado em um único pedido.
2. **Não há tempo por palavra na documentação.** Testei usar a Kokoro como guia para localizar as palavras em outro áudio. Entre vozes da própria Kokoro, o erro mediano foi de 0 a 5 ms e o máximo, 29 ms (144 palavras). Com Ludo o erro deve ser maior, pois as vozes da Kokoro têm ritmo parecido; é preciso repetir o teste com uma amostra real.

## B6. Fontes de anatomia 3D

| Fonte | Licença | Avaliação |
|---|---|---|
| [BodyParts3D](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html) | CC BY 4.0, com crédito | **Recomendada.** Malhas simplificadas de 62 e 136 MB. Só um homem adulto; não cobre toda variação |
| [Z-Anatomy](https://github.com/Z-Anatomy/Models-of-human-anatomy) | CC BY-SA 4.0, com partes não comerciais (rim, ouvido interno) | Só para consulta |
| [NIH 3D](https://3d.nih.gov/terms) | Varia por modelo | Conferir uma a uma |

---

# C. Plano de melhorias

## Essenciais, antes do primeiro vídeo

| Melhoria | Problema → solução | Benefício | Como implementar | Depende de | Validação |
|---|---|---|---|---|---|
| **E1. Confirmar Ludo (concluída)** | Voz não confirmada → consultar o catálogo com a sua chave | Evita refazer tudo | Rodar `ferramentas\verificar_voz.py`; gerar uma amostra; você ouve | Sua chave | Resultado "OK" e sua aprovação |
| **E2. Novo projeto no D:** | Canal antigo misturado → criar `a raiz do repositório` com cópia do motor | Preserva os 16 vídeos | Copiar `sistema` e os dois arquivos de `Testes`; caminhos em `config.json`; Git local | — | Um quadro de teste gravado só na nova raiz |
| **E3. Voz Ludo com tempo por palavra** | Google não informa os tempos → alinhar pela Kokoro | Mantém a sincronia | `voz_gemini.py` e `alinhar.py`, com a mesma saída `tempos.json` | E1 | Erro mediano ≤50 ms e máximo ≤120 ms em 30 palavras conferidas |
| **E4. Dossiê de afirmações** | Fonte por vídeo → tabela por frase | Bloqueia erro científico | `afirmacoes.csv` e validador que impede o render | — | Nenhuma frase factual sem fonte |
| **E5. Primeiro quadro** | Olhos fechados e sem texto → corrigir a piscada e exigir título | Melhora a parada e a capa | Piscar a partir de 1,2 s; capa verificada | — | Quadro 0 legível sem som |
| **E6. Área segura e SRT** | Títulos nas bordas, sem SRT | Legível nas três redes | Caixa máxima de 840 px; legenda em y=1.380; gerar SRT | — | Teste automático e rascunho no celular |
| **E7. Anatomia de fonte conhecida** | Órgãos desenhados à mão → BodyParts3D | Precisão | Baixar, converter e catalogar | ~200 MB | Comparação com atlas em três vistas |
| **E8. Escuta e revisão humana** | Nada foi ouvido → parada obrigatória | Pega o que eu não consigo | Pacote de revisão de 2 minutos | Você | Aprovação registrada |
| **E9. Liberar espaço no C:** | 999 MB livres | Estabilidade | Configurações do Windows → Armazenamento, feito por você | Você | Pelo menos 10 GB livres |

## Importantes, nas primeiras semanas

| Melhoria | Problema → solução | Benefício | Como implementar | Depende de | Validação |
|---|---|---|---|---|---|
| **I1. Variar a estrutura** | Seis cenas sempre → seis formatos narrativos | Menos repetição | Regra: não repetir formato em sequência | — | Últimos cinco vídeos com três formatos ou mais |
| **I2. Prévia animada** | Erro descoberto após o render → assistir em baixa resolução | Menos retrabalho | Modo `previa` a 360×640, com voz e legenda | E2, E3 | Nenhum render final sem prévia aprovada |
| **I3. Duas linguagens visuais** | Low-poly em órgãos → mundo facetado, corpo liso | Clareza e identidade | Materiais `tecido`, `mucosa`, `osso` e `fluido` | E7 | Três quadros-modelo aprovados |
| **I4. Métricas em CSV** | Sem aprendizado → registro manual | Decisões com dados | `metricas.csv` e resumo automático | Publicações | Dados de 24 h, 7 e 28 dias |
| **I5. Fila sem duplicidade** | Dois processos no mesmo vídeo → trava única | Economia | Criar pasta de trava, operação que só um consegue | E2 | Teste com dois processos |
| **I6. Limpeza de quadros** | 2,5 GB por vídeo | Espaço | Listar quadros de vídeos aprovados há 30 dias e pedir seu OK | — | Nada apagado sem autorização |
| **I7. Lista de publicação** | Rótulo de IA esquecido → lista de publicação | Evita perder recomendação | `publicacao.md` com campo obrigatório | — | Campo preenchido nas três redes |

**Ordem sugerida:** E1 → E2 → E3/E5/E6 → E4 → E7 → I2/I3 → primeiro vídeo → E8.

---

# F. Evolução futura

**Indispensável agora:** E1 a E9. **Vale depois:**

| Quando | Evolução | Por quê |
|---|---|---|
| Após 10 vídeos | Biblioteca de "viagens" (vaso, esôfago, sinapse, pele em camadas) | O segundo vídeo de um sistema custa bem menos que o primeiro |
| Após 10 vídeos | Séries nomeadas | Hipótese de converter melhor em seguidores |
| Após 20 vídeos | Relatório automático de padrões por formato e gancho | Antes disso a amostra é pequena |
| Após 20 vídeos | Versão longa (3 a 8 min) dos temas vencedores | O Plano Sagital mostra demanda em português |
| Com receita ou parceria | Revisor da área da saúde | Reduz risco e abre caminho ao selo do YouTube |
| Se a cota limitar | Avaliar plano pago de voz | Custo baixo, mas só com sua autorização |
| Depois | Importar métricas por API | Exige contas e permissões |

## Limites desta auditoria

- Não ouvi nenhum áudio, nem dos seus vídeos nem das referências.
- Observei oito Shorts no YouTube. Não analisei vídeos dentro do TikTok ou do Instagram.
- Não gerei nem ouvi áudio com a Ludo. A aprovação da voz é sua; o verificador confirmou que ela existe no catálogo.
- Não consegui abrir a página da Meta que ensina a aplicar o rótulo de IA nem um dos estudos de engajamento.
- Nenhum arquivo dos projetos anteriores foi alterado, e `a raiz do repositório` não foi criado.

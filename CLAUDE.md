# Lume Explica: por onde começar

Vídeos curtos de saúde, em português, feitos por código. Este repositório tem tudo o que a produção precisa, menos chaves, programas externos e vídeos prontos. Só a ordem de leitura fica aqui; as regras ficam nos arquivos.

0. Máquina nova: seguir `INSTALACAO.md` e rodar `diagnostico.py` até não haver FALTA.
1. `METODO_LUME.md`: regras em vigor (voz, lotes, humor, trava de coerência, portões). Ler antes de cada vídeo.
2. `preferencias/MEMORY.md`: índice do que o dono já pediu e corrigiu. Ler o índice inteiro e abrir os arquivos ligados ao que for fazer.
3. `PAUTA_TEMAS.md`: lote atual e o que está parado. `PRODUCAO_CONTINUA.md`: estado e retomada.
4. `DIRECAO_PROXIMOS_VIDEOS.md` e `ESPECTADOR_CEGO.md`: antes do storyboard e nas revisões.
5. `APRENDIZADOS.md`: detalhes técnicos. Abrir a seção necessária.
6. `projeto/CLAUDE.md`: comandos.
7. `PROMPT_PRODUCAO.md`: processo original, útil para pesquisa, fontes, capa e métricas.

Se dois arquivos discordarem, vale o pedido mais recente do usuário; depois, esta ordem. Se a dúvida for de preferência dele, perguntar.

Nunca publicar, ativar cobrança, trocar a voz nem apagar arquivos do usuário sem OK. Nunca mostrar as chaves de `segredos/` nem colocá-las no git.

## Onde fica cada coisa

- `projeto/`: motor (`lume.py`, `sistema/`, `ferramentas/`). `templates/`: modelos de um vídeo novo.
- `videos/`: um vídeo por pasta. Os sete que já vêm são exemplos para estudar, só com código e texto: 24 (`dedo_envelheceu`), 30 (`placa_inquilina`), 33 (`descanso_series`), 41 (`proteina_vagas`), o mais recente (`nota_do_sono`) e dois do Blender (`00_teste_sistema`, `barriga_ronca`). As folhas de quadros deles estão em `referencias/`: olhar antes de animar. Em `referencias/sistemas_energeticos/` há a cena inteira de um vídeo aprovado feito fora do `lume.py` (seção 3.11 do método).
- `entregas/`: o que `fecha.sh` entrega. Traz roteiro ou legenda dos vídeos já feitos, para `ja_fiz.py` achar tema repetido; os MP4 não vão para o git.
- Outros vídeos citados nos documentos (pastas `2026-12_...`, `backups/`, `amostras_...`) ficaram na máquina original: não procurar.

## Manter em dia

Retorno do dono: gravar o princípio no `METODO_LUME.md` e, se for preferência, em `preferencias/` (um arquivo por assunto e uma linha no índice). A memória automática do agente não viaja com o repositório; `preferencias/`, sim.

## Trocar aprendizados entre máquinas

Ao começar: `bash sincronizar.sh baixar`. Mostra só o que é novo; ler isso basta, sem reler os documentos. Depois de um retorno do dono: criar um arquivo curto em `aprendizados/` (modelo em `aprendizados/LEIA.md`) e rodar `bash sincronizar.sh enviar "mensagem"`. Em conflito, nunca descartar um lado nem usar `--force`.

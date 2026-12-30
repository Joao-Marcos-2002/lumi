# Canal de vídeos curtos de saúde

**As regras em vigor estão em `METODO_LUME.md`**, na raiz do repositório, junto de `PAUTA_TEMAS.md`, `APRENDIZADOS.md` e `PROMPT_PRODUCAO.md`. Este arquivo resume os comandos; se discordar do método, vale o método. Em resumo:

- Só saúde, corpo humano e ciência ou tecnologia aplicada à saúde. Precisão científica acima de tudo.
- Voz: a da seção 1 do método (Will Deep desde o vídeo 14). O caminho da Ludo (`config.json`) continua instalado. Não trocar sem o usuário mandar.
- Nunca ativar cobrança, publicar, agendar ou apagar arquivos alheios sem o OK do usuário. Nunca mostrar a chave de `segredos`.
- Blender, FFmpeg e Kokoro ficam em `ferramentas_externas/` ou onde `projeto/config.local.json` indicar. A Kokoro só mede tempos, nunca entra no vídeo.
- Nada pesado vai para o git (ver `.gitignore`). O tamanho dos lotes está na seção 0 do método.
- Claude não ouve áudio: a escuta é do usuário.
- Todo vídeo termina com o convite "se gostou, curta e siga para mais", sem pergunta "e você...?". O validador confere.
- Economia é prioridade: tokens e cota de voz. Ao terminar cada vídeo, rode `economia V` e atualize `APRENDIZADOS.md`.

## Comandos

No Git Bash, a partir da raiz: `cd projeto; . ferramentas/_amb.sh; $PY lume.py ...`. No PowerShell: `ferramentas_externas\venv\Scripts\python.exe -X utf8 projeto\lume.py ...` (ou o Python de `config.local.json`).

`novo` → trava de coerência (`roteiro/coerencia.md`), roteiro, afirmações, storyboard → `validar` → `portao` P1 e P2 → voz (`ferramentas/voz_externa.py gerar`, depois `voz`) → cena (`cenas/cena.js` no 2D, `cenas/cena.py` e `checa` no Blender) → `folha` → `previa` → `olha` → `portao` P3 → `ferramentas/fecha.sh` (render, montagem, exame e entrega). Também: `qualidade` (automático após prévia e final), `olha`, `economia`, `montar`, `conferir`, `fila`, `estado`.

- `ferramentas/anatomia_importar.py --buscar "nome em inglês"` acha peças; com o código FMA, converte. No `cena.py`: `peca("FMA7088", "tecido", altura, pos)`.
- Cada portão guarda o que aprovou: mudou fala ou fonte, caem P1 e P2; storyboard, P2; cena, voz ou motor, P3 (com prévia nova). A evidência diz o que foi conferido naquele vídeo; frase repetida é recusada; prévia e `final` refazem só os quadros cuja imagem mudou (`sistema/impressao.py`).
- `episodio.json`: `texto` (tela) e `fala` (voz) com o mesmo número de palavras; use `~` para unir palavras faladas que valem uma na tela (`100` ↔ `cem`, `306` ↔ `trezentos~e~seis`). Mudou o texto de uma cena: `voz` pede só ela. Para outra leitura do mesmo texto, ponha `"variante_voz": 1` **dentro da cena** (gasta um pedido).
- Peças prontas (sala, colegas, balão, sistema digestivo, tubo em corte): `sistema/pecas.py`.
- Exemplo completo e funcional: `videos/00_teste_sistema`.

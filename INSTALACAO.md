# Instalar em outra máquina (Windows 10 ou 11)

## 1. Antes

- [Git para Windows](https://git-scm.com/download/win) (traz o Git Bash), [Node.js](https://nodejs.org) 22 ou mais novo, [Python 3.12](https://www.python.org/downloads/) e Google Chrome ou Edge.
- Cerca de 3 GB para os programas e mais de 20 GB livres para produzir (o render final exige).
- Clonar numa pasta **sem espaços no caminho** e fora do OneDrive, por exemplo `D:\LumeExplica`.

## 2. Instalar

Na pasta do repositório, no PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File .\instalar.ps1
```

Baixa FFmpeg 9.1 (119 MB), os modelos da Kokoro (354 MB) e o Blender 5.2.5 (406 MB) para `ferramentas_externas/`, e cria o ambiente Python. Não mexe no resto do computador e pode ser repetido. `-SemBlender` pula o Blender, usado só nos vídeos com `cena.py`; os 2D com `cena.js` não precisam dele.

Se os programas já existirem na máquina, dá para apontar para eles em `projeto/config.local.json` (exemplo no topo de `projeto/sistema/conf.py`).

## 3. Chaves

Cada máquina cadastra a sua. A chave não aparece na tela e fica em `segredos/`, fora do git:

```powershell
.\ferramentas_externas\venv\Scripts\python.exe -X utf8 projeto\ferramentas\voz_externa.py guardar-chave
```

A voz em uso é a Will Deep (`CstacWqMhJQlnfLPxRG4`). A conta do ElevenLabs precisa tê-la na lista; para conferir, sem gastar crédito, use `vozes` no lugar de `guardar-chave`. Uso comercial exige plano pago. A chave do Gemini só serve para a voz antiga (Ludo).

## 4. Conferir

```powershell
.\ferramentas_externas\venv\Scripts\python.exe -X utf8 diagnostico.py
```

Não gasta crédito. Com `--imagem`, também desenha três quadros de um exemplo.

## 5. Produzir

Abrir o agente nesta pasta e dizer "continua". Ele lê `CLAUDE.md` (ou `AGENTS.md`) e segue a pauta.

## Limites

- Vídeo novo sai no mesmo padrão, não idêntico: roteiro e animação dependem do modelo usado, e a voz varia a cada geração.
- Os exemplos em `videos/` vêm sem áudio. Dá para desenhar os quadros, não para refazer o vídeo completo.
- Importar peças novas de anatomia pede os arquivos originais do BodyParts3D (cerca de 210 MB; origem em `assets_compartilhados/CATALOGO.csv`) em `assets_compartilhados/anatomia/bodyparts3d/original/`. As já convertidas estão aqui.
- Duas máquinas produzindo ao mesmo tempo podem escolher o mesmo tema: fazer `git pull` antes e `git push` depois de cada lote.

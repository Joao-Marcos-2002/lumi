# Lume Explica

Vídeos curtos de saúde, em português, feitos por código com a ajuda de um agente de IA. Este repositório traz o motor, o método e os materiais. Abaixo, como usar em outra máquina.

## Como usar o Lume Explica em outra máquina

Serve para Windows 10 ou 11. Os passos 1 a 5 são feitos uma vez só.

Você vai precisar de:

- pelo menos 25 GB livres no disco;
- uma conta no Claude (ou em outro agente que rode comandos no computador);
- uma conta no ElevenLabs com a voz **Will - Deep, Smooth and Affectionate**.

Os comandos são colados no **PowerShell**: abra o menu Iniciar, digite `PowerShell` e tecle Enter. Os exemplos usam `D:\LumeExplica`. Se o computador não tiver disco D:, troque por `C:\LumeExplica` em todos os comandos.

### 1. Instalar os programas básicos

Cole um por vez:

```powershell
winget install -e --id Git.Git
```

```powershell
winget install -e --id OpenJS.NodeJS.LTS
```

```powershell
winget install -e --id Python.Python.3.12
```

Tenha também o Google Chrome ou o Edge (o Edge já vem no Windows).

**Feche o PowerShell e abra de novo**, para ele reconhecer os programas.

Se o `winget` não existir, baixe pelos sites: [Git](https://git-scm.com/download/win), [Node.js](https://nodejs.org) (22 ou mais novo) e [Python 3.12](https://www.python.org/downloads/) (tem que ser a 3.12).

### 2. Baixar o projeto

```powershell
git clone https://github.com/Joao-Marcos-2002/lumi.git D:\LumeExplica
```

A pasta não pode ter espaço no caminho nem ficar dentro do OneDrive.

### 3. Instalar as ferramentas de vídeo

```powershell
powershell -ExecutionPolicy Bypass -File D:\LumeExplica\instalar.ps1
```

Baixa cerca de 900 MB, mais os pacotes do Python: FFmpeg, Blender e o programa que mede o tempo das palavras. Fica tudo dentro da pasta do projeto. Se a internet cair, rode o mesmo comando de novo.

### 4. Cadastrar a chave da voz

É a única chave necessária.

1. No site do ElevenLabs, abra a área de chaves de API (*API Keys*) e crie uma. Se o site pedir permissões, ela precisa gerar fala (*Text to Speech*), ler as vozes (*Voices*) e ler os dados da conta (*User*).
2. Cole o comando, cole a chave quando ele pedir e tecle Enter. Ela não aparece na tela; é assim mesmo.

```powershell
cd D:\LumeExplica; .\ferramentas_externas\venv\Scripts\python.exe -X utf8 projeto\ferramentas\voz_externa.py guardar-chave
```

3. Confira se a voz está na conta. Não gasta crédito:

```powershell
cd D:\LumeExplica; .\ferramentas_externas\venv\Scripts\python.exe -X utf8 projeto\ferramentas\voz_externa.py vozes
```

Procure `CstacWqMhJQlnfLPxRG4` na lista. Se não aparecer, adicione a voz "Will - Deep, Smooth and Affectionate" às suas vozes no site do ElevenLabs e rode de novo.

A chave fica só naquela máquina, na pasta `segredos`. Nunca a envie para o GitHub nem a cole na conversa com o agente.

### 5. Conferir se está tudo certo

```powershell
cd D:\LumeExplica; .\ferramentas_externas\venv\Scripts\python.exe -X utf8 diagnostico.py --imagem
```

Não gasta crédito. No fim deve aparecer **Pronto para produzir**. Se aparecer `FALTA`, a própria linha diz o que fazer.

### 6. Produzir

1. Abra o Claude na pasta `D:\LumeExplica` (no aplicativo, aba Code, escolha essa pasta).
2. Escreva, por exemplo:

> Leia o CLAUDE.md e continue a produção. Faça só um vídeo e pare para eu avaliar.

Em outro agente, troque `CLAUDE.md` por `AGENTS.md`.

Comece com um vídeo só, para conferir voz, imagem e som. Depois, "continua" já faz os próximos em sequência, **até acabar o crédito**; se quiser menos, diga quantos.

Os vídeos prontos aparecem em `D:\LumeExplica\entregas`. Nada é publicado sozinho.

### 7. Manter as máquinas iguais

O GitHub não atualiza sozinho. Peça ao agente:

- **antes de começar:** "Baixe as novidades do GitHub";
- **depois de terminar:** "Envie as mudanças para o GitHub".

Uma vez por máquina, dê um apelido a ela (sem nome de pessoa):

```powershell
git -C D:\LumeExplica config lume.maquina maquina2
```

O agente mostra só os aprendizados novos da outra máquina e junta os dois lados. Se houver conflito, nada se perde: ele segue `aprendizados/LEIA.md` e pergunta só o que for realmente oposto.

Assim vão as regras novas, a pauta e os textos dos vídeos feitos. Os MP4 não vão: guarde-os em outro lugar.

Para **baixar** não é preciso login enquanto o repositório for público. Para **enviar**, o Git abre uma janela de login do GitHub na primeira vez, e a conta precisa ter permissão no repositório.

Evite produzir nas duas máquinas ao mesmo tempo: elas podem escolher o mesmo tema.

### Se algo der errado

| O que aparece | O que fazer |
|---|---|
| `git` ou `winget` não é reconhecido | Fechar e abrir o PowerShell; se continuar, instalar pelo site |
| `Falta o Python 3.12` | Instalar a 3.12; outra versão não serve |
| `O caminho tem espacos` | Mover o projeto para uma pasta como `D:\LumeExplica` |
| `Falhou o download` | Rodar o instalador de novo |
| `SEM CHAVE` | Refazer o passo 4 |
| `ERRO DO ELEVENLABS 401` | Chave errada, vencida ou sem permissão: criar outra e refazer o passo 4 |
| Outra mensagem | Copiar a mensagem inteira e mandar para o agente |

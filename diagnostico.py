"""O que falta nesta máquina para produzir? Não gasta crédito nem usa a internet. Uso: diagnostico.py [--imagem]
--imagem desenha 3 quadros do vídeo de exemplo (alguns segundos)."""
import importlib.util, os, shutil, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parent; sys.path.insert(0, str(R / "projeto/sistema")); sys.dont_write_bytecode = True
from conf import AMB, BL, C, FF, FP, PY, RAIZ
falta = 0
def diz(ok, nome, dica="", grave=True):
    global falta; falta += (not ok and grave); print("OK   " if ok else "FALTA" if grave else "AVISO", nome, "" if ok else "-> " + dica)
def roda(*a): 
    try: return subprocess.run(a, capture_output=True, text=True, encoding="utf-8", errors="replace", env=AMB, timeout=60).stdout.strip()
    except (OSError, subprocess.TimeoutExpired): return ""
diz(" " not in str(R), "caminho sem espaços", "mover o repositório")
diz(roda(FF, "-version").startswith("ffmpeg"), "FFmpeg", "rodar instalar.ps1"); diz(roda(FP, "-version").startswith("ffprobe"), "FFprobe", "rodar instalar.ps1")
n = roda("node", "--version"); diz(n[1:].split(".")[0].isdigit() and int(n[1:].split(".")[0]) >= 22, f"Node 22 ou mais novo ({n or 'ausente'})", "instalar o Node.js")
diz(bool(shutil.which("cygpath") or shutil.which("git")), "Git (Git Bash)", "instalar o Git para Windows")
diz(Path(PY).exists(), "Python do projeto", "rodar instalar.ps1")
diz(roda(PY, "-c", "import numpy, soundfile, kokoro_onnx, misaki; print('ok')") == "ok", "pacotes Python", "rodar instalar.ps1")
diz(all((Path(C["kokoro_modelos"]) / a).exists() for a in ("kokoro-v1.0.onnx", "voices-v1.0.bin")), "modelos da Kokoro (medem o tempo das palavras)", "rodar instalar.ps1")
diz(Path(BL).exists(), "Blender (só para vídeos com cena.py)", "rodar instalar.ps1 sem -SemBlender", False)
L = [os.environ.get("LUME_CHROME", ""), "C:/Program Files/Google/Chrome/Application/chrome.exe", os.environ.get("LOCALAPPDATA", "") + "/Google/Chrome/Application/chrome.exe", "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe", "C:/Program Files/Microsoft/Edge/Application/msedge.exe"]
diz(any(x and Path(x).exists() for x in L), "Chrome ou Edge", "instalar, ou indicar em LUME_CHROME")
diz(all((RAIZ / "assets_compartilhados" / a).exists() for a in ("js/three.core.js", "js/three.module.js", "fontes_tipograficas/Montserrat-ExtraBold.ttf")), "fonte e Three.js", "refazer o clone")
diz((RAIZ / "segredos/eleven.key").exists(), "chave do ElevenLabs", "voz_externa.py guardar-chave (INSTALACAO.md, passo 3)", False)
g = shutil.disk_usage(RAIZ).free / 2**30; diz(g >= 20, f"espaço livre: {g:.0f} GB", "o render final exige 20 GB", False)
if "--imagem" in sys.argv:
    V = RAIZ / "videos/2026-12_nota_do_sono"; r = subprocess.run(["node", str(RAIZ / "projeto/sistema/render2d.mjs"), V.as_posix(), "folha", "0/1", "2,12,24"], capture_output=True, text=True, encoding="utf-8", errors="replace", env=AMB, timeout=120)
    diz(r.returncode == 0, "desenho de 3 quadros em " + str(V / "renders/previas/f2d"), (r.stdout + r.stderr)[-400:])
print("\nPronto para produzir." if not falta else f"\n{falta} item(ns) a resolver."); sys.exit(bool(falta))

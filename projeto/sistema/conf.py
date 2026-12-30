"""Caminhos e ambiente comuns. A raiz e a pasta do repositorio, onde quer que ele esteja.
Ferramentas: ferramentas_externas/ (instalar.ps1) ou, se ja existirem na maquina, projeto/config.local.json (fora do git), ex.:
  {"python": "D:/x/python.exe", "ffmpeg": "D:/x/ffmpeg.exe", "ffprobe": "...", "blender": "...", "kokoro_modelos": "D:/x/modelos"}
Todo processo iniciado pelo sistema usa AMB, que mantem temporarios e caches dentro da raiz."""
import json, os, shutil, sys
from pathlib import Path
SIS = Path(__file__).resolve().parent; PROJ = SIS.parent; RAIZ = PROJ.parent; EXT = RAIZ / "ferramentas_externas"
C = json.loads((PROJ / "config.json").read_text(encoding="utf-8")); _l = PROJ / "config.local.json"
_L = json.loads(_l.read_text(encoding="utf-8-sig")) if _l.exists() else {}
def _acha(nome, padrao, exe=None):
    a = _L.get(nome) or next((str(x) for x in sorted(EXT.glob(padrao), reverse=True)), None) or (exe and shutil.which(exe)) or str(EXT / padrao)
    return Path(a).as_posix()
FF, FP = _acha("ffmpeg", "ffmpeg-*/bin/ffmpeg.exe", "ffmpeg"), _acha("ffprobe", "ffmpeg-*/bin/ffprobe.exe", "ffprobe")
BL, PY = _acha("blender", "blender-*/blender.exe", "blender"), _acha("python", "venv/Scripts/python.exe")
C["kokoro_modelos"] = _acha("kokoro_modelos", "kokoro_modelos")
_t, _c = str(RAIZ / "temporarios"), RAIZ / "cache"
for _d in (_t, _c, RAIZ / "segredos"): Path(_d).mkdir(exist_ok=True)
AMB = {**os.environ, "TEMP": _t, "TMP": _t, "PIP_CACHE_DIR": str(_c / "pip"), "HF_HOME": str(_c / "hf"), "BLENDER_USER_RESOURCES": str(_c / "blender"),
       "PYTHONNOUSERSITE": "1", "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1"}
if __name__ == "__main__" and sys.argv[1:] == ["shell"]:      # usado por ferramentas/_amb.sh
    import shlex; print("\n".join(f"{k}={shlex.quote(v)}" for k, v in dict(FF=FF, BL=BL).items()))

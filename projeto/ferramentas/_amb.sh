# Ambiente comum dos scripts. R = raiz (caminho do bash), RW = raiz (caminho do Windows), FF, BL e a funcao PY.
R="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"; RW="$(cygpath -m "$R")"; mkdir -p "$R/temporarios" "$R/cache"
PYX=$(sed -n 's/.*"python" *: *"\([^"]*\)".*/\1/p' "$R/projeto/config.local.json" 2>/dev/null); [ -n "$PYX" ] || PYX="$R/ferramentas_externas/venv/Scripts/python.exe"
export PYTHONDONTWRITEBYTECODE=1
eval "$("$PYX" -X utf8 "$RW/projeto/sistema/conf.py" shell | tr -d '\r')"
pylume () { "$PYX" -X utf8 "$@"; }; PY=pylume
export RW

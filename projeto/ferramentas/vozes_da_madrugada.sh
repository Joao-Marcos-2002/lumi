# Espera a meia-noite do Pacifico, pede as narracoes (1 pedido por video) e gera as previas. Uso: vozes_da_madrugada.sh <epoch de inicio> video...
. "$(dirname "${BASH_SOURCE[0]}")/_amb.sh"
PY="pylume $RW/projeto/lume.py"; A=$1; shift
while [ "$(date +%s)" -lt "$A" ]; do sleep 30; done
ok=(); for v in "$@"; do echo "== voz $v"; if $PY voz $v; then ok+=($v); else echo "FALHOU voz $v"; fi; done
for v in "${ok[@]}"; do echo "== previa $v"; $PY previa $v 2>&1 | tail -3; $PY qualidade $v | tail -6; done

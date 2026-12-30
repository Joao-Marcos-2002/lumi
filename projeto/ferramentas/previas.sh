# Faz as previas em sequencia e a folha olha.png de cada uma. Uso: previas.sh video1 video2 ... (sem o prefixo 2026-12_)
. "$(dirname "${BASH_SOURCE[0]}")/_amb.sh"
cd $R/projeto;
for v in "$@"; do echo "== $(date +%T) $v"; $PY lume.py previa 2026-12_$v > ../videos/2026-12_$v/logs/previa.log 2>&1; r=$?; echo "previa saida $r"; [ $r = 0 ] && $PY lume.py olha 2026-12_$v 2>&1 | tail -15 || tail -8 ../videos/2026-12_$v/logs/previa.log; done; date +%T

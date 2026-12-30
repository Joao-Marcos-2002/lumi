# Prévia e todas as conferências (as que só leem a prévia rodam juntas). Uso: prova.sh VIDEO
. "$(dirname "${BASH_SOURCE[0]}")/_amb.sh"
cd $R/projeto; V=$1; P=../videos/$V; L=$P/logs
$PY lume.py previa $V > $L/previa.log 2>&1; R=$?; grep -v QUADROS $L/previa.log | tail -12; [ $R = 0 ] && [ -f $P/renders/previa.mp4 ] || { echo "PREVIA FALHOU ($R)"; exit 1; }
$PY lume.py olha $V > $L/p_olha.log 2>&1 & $PY lume.py qualidade $V > $L/p_qual.log 2>&1 & $PY sistema/primeira.py medir $P > $L/p_prim.log 2>&1 & $PY ferramentas/piso.py $V > $L/p_piso.log 2>&1 & bash ferramentas/cego.sh $V > $L/p_cego.log 2>&1 & wait
for f in olha qual prim piso cego; do echo "== $f"; tail -25 $L/p_$f.log | cut -c1-260; done

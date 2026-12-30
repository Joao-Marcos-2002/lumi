# Folhas de contato em 3 processos. Uso: folhas.sh <pasta do video> "C1 C2;C3 C4;C5 C6" [-t0.5 -t2 ...]   -> renders/previas/x.png
. "$(dirname "${BASH_SOURCE[0]}")/_amb.sh"

cd "$1"; G="$2"; shift 2; IFS=';' read -ra L <<< "$G"; n=0
for g in "${L[@]}"; do n=$((n+1)); ( "$BL" -b --factory-startup --python-exit-code 1 --python cenas/cena.py -- folha $g "$@" > logs/fp_$n.log 2>&1 || grep -E "Error|line|rror:" logs/fp_$n.log | tail -6 ) & done; wait
cd renders/previas; I=(); k=0; F=""; S=""; for c in ${G//;/ }; do I+=(-i $c.png); F+="[$k]scale=1500:-1[v$k];"; S+="[v$k]"; k=$((k+1)); done
if [ $k -gt 1 ]; then "$FF" -v error -y "${I[@]}" -filter_complex "$F${S}vstack=inputs=$k" x.png; else cp ${G}.png x.png; fi

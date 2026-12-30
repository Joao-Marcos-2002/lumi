# Junta a 1a linha da cena + pecas_comuns.js + o resto. Uso: junta.sh VIDEO   (escreva em cenas/fonte.js; cena.js e gerado)
. "$(dirname "${BASH_SOURCE[0]}")/_amb.sh"
cd $R/videos/$1/cenas || exit 1; { head -1 fonte.js; cat ../../../projeto/ferramentas/pecas_comuns.js; tail -n +2 fonte.js; } > cena.js
S=../../../projeto/sistema; T=$R/temporarios/junta_$1.js; { cat $S/desenho2d.js $S/palco.js $S/boneco.js $S/elenco.js $S/elenco2.js $S/lugares3d.js cena.js; } > $T; R=$(node --check "$(cygpath -m $T)" 2>&1); C=$?; rm -f $T; [ $C = 0 ] || { echo "$R" | head -6; exit 1; }

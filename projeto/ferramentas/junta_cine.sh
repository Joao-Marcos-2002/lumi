# Como junta.sh, mais cinema_comum.js (antecipacao, compressao, camera, linhas). Uso: junta_cine.sh VIDEO [pecas_perfil ...] (pecas opcionais, sem .js)
. "$(dirname "${BASH_SOURCE[0]}")/_amb.sh"
X=(); for p in "${@:2}"; do X+=("../../../projeto/ferramentas/$p.js"); done
cd $R/videos/$1/cenas || exit 1; { head -1 fonte.js; cat ../../../projeto/ferramentas/pecas_comuns.js ../../../projeto/ferramentas/cinema_comum.js "${X[@]}"; tail -n +2 fonte.js; } > cena.js
S=../../../projeto/sistema; T=$R/temporarios/juntac_$1.js; cat $S/desenho2d.js $S/palco.js $S/boneco.js $S/elenco.js $S/elenco2.js $S/lugares3d.js cena.js > $T; R=$(node --check "$(cygpath -m $T)" 2>&1); C=$?; rm -f $T; [ $C = 0 ] || { echo "$R" | head -6; exit 1; }

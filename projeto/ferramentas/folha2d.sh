# Folha de quadros soltos de um video em palco 3D, em 3 processos. Uso: folha2d.sh VIDEO COLUNAS t1,t2,...   -> renders/previas/f2d.png
. "$(dirname "${BASH_SOURCE[0]}")/_amb.sh"
cd $R/videos/$1 || exit 1; mkdir -p renders/previas logs; rm -f renders/previas/f2d/*.png
for k in 0 1 2; do LARG=${LARG:-270} timeout 90 node ../../projeto/sistema/render2d.mjs "$(cygpath -m $PWD)" folha $k/3 $3 > logs/folha_$k.log 2>&1 & done; wait; grep -h Error logs/folha_*.log && exit 1
"$FF" -v error -y -framerate 1 -i renders/previas/f2d/%03d.png -vf "tile=$2x$(( ($(echo $3 | tr ',' '\n' | wc -l) + $2 - 1) / $2 )):padding=4" -frames:v 1 renders/previas/f2d.png && cygpath -m $PWD/renders/previas/f2d.png

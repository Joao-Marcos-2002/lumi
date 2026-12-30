# Folha de quadros e legenda para o espectador cego (ESPECTADOR_CEGO.md). Uso: cego.sh VIDEO   (depois de lume.py previa)
. "$(dirname "${BASH_SOURCE[0]}")/_amb.sh"
cd $R/videos/$1 || exit 1; O=$RW/cache/cego; mkdir -p $O
"$FF" -v error -y -i renders/previa.mp4 -vf "fps=1/1.5,scale=230:-1,tile=8x5:padding=4" -frames:v 1 $O/quadros.png && "$FF" -v error -y -i renders/montagem_previa/leg.ass -f srt - | sed -e 's/<[^>]*>//g' -e 's/{[^}]*}//g' > $O/legenda.srt && echo "$O/quadros.png e legenda.srt prontos"

# Teste do tamanho pequeno: capa da prévia (primeiro quadro) cortada em 3:4, a 120 px, ao lado das últimas 5 capas entregues. Uso: grade.sh VIDEO
. "$(dirname "${BASH_SOURCE[0]}")/_amb.sh"
cd $R/videos || exit 1; V=$1; [ -f "$V/renders/previa.mp4" ] || { echo "sem previa: $V"; exit 1; }
O="$V/renders/previas"; mkdir -p "$O"; T="$O/grade_tmp"; mkdir -p "$T"; i=0
for f in "$V/renders/previa.mp4" $(ls -t */final/*_capa.png | grep -v "^$V/" | head -5); do i=$((i+1)); "$FF" -v error -y -i "$f" -vf "scale=1080:1920,crop=1080:1440:0:240,scale=120:160,pad=126:166:3:3:white" -frames:v 1 "$T/$i.png" || exit 1; done
"$FF" -v error -y -framerate 1 -i "$T/%d.png" -frames:v 1 -vf "tile=${i}x1" "$O/grade.png" && echo "$R/videos/$O/grade.png (a primeira é a nova)"

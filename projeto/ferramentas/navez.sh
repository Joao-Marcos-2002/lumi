# Roda um comando pesado de cada vez, por ordem de chegada. Uso: navez.sh COMANDO ...   (espera ate 90 min)
# A vez guarda o PID de quem a segura; se esse processo ja morreu (ou nunca escreveu o PID), o proximo solta a vez sozinho.
. "$(dirname "${BASH_SOURCE[0]}")/_amb.sh"
B=$R/temporarios; L=$B/vez_render; F=$B/fila_render; mkdir -p $F; T=$F/$(date +%s%N).$$; touch $T; trap 'rm -f $T' EXIT
for n in $(seq 1 2700); do touch $T; find $F -type f -mmin +0.5 -delete 2>/dev/null
 if [ "$(ls $F | head -1)" = "${T##*/}" ]; then
  if mkdir $L 2>/dev/null; then echo $$ > $L/dono; break; fi
  d=$(cat $L/dono 2>/dev/null); if [ -n "$d" ]; then kill -0 $d 2>/dev/null || rm -rf $L; else [ -n "$(find $L -maxdepth 0 -mmin +30 2>/dev/null)" ] && rm -rf $L; fi
 fi; [ $n = 2700 ] && { echo "sem vez"; exit 9; }; sleep 2; done
rm -f $T; trap 'rm -rf $R/temporarios/vez_render' EXIT; "$@"

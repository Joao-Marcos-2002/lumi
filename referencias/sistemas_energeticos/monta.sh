# Render completo em 5 processos, mais áudio. Uso: monta.sh. A narração (voz_original.wav) não vai para o git: colocá-la nesta pasta.
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1; . ../../projeto/ferramentas/_amb.sh; export FF; "$PYX" -X utf8 sons.py
T=1376; rm -f parte_*.mp4; P=276
for k in 0 1 2 3 4; do a=$((k*P)); b=$((a+P)); [ $b -gt $T ] && b=$T; node render.mjs parte $a $b & done; wait
ls parte_*.mp4 | sed "s/.*/file '&'/" > lista.txt
"$FF" -v error -y -f concat -safe 0 -i lista.txt -i voz_original.wav -i efeitos.wav -filter_complex "[1:a]aresample=48000,atempo=1.08,volume=1[v];[2:a]aresample=48000,volume=.8[e];[v][e]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14.5:TP=-1.5:LRA=9,aresample=48000[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t 45.87 -movflags +faststart SISTEMAS_ENERGETICOS_LUME_v3.mp4

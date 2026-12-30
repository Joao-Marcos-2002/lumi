# Remonta so o som e a imagem ja renderizada, confere e entrega (quando o final falhou apenas no pico). Uso: remonta.sh VIDEO PASTA_DE_ENTREGA
. "$(dirname "${BASH_SOURCE[0]}")/_amb.sh"
cd $R/projeto; V=$1; P=$RW/videos/$V; O="$R/entregas/$2"
$PY sistema/montar.py $P > $P/logs/final.log 2>&1 && $PY lume.py conferir $V >> $P/logs/final.log 2>&1 && $PY sistema/qualidade.py $P final >> $P/logs/final.log 2>&1; R=$?
echo "$V saida $R, OKs: $(grep -c '^OK' $P/logs/final.log)"; grep "AVISO\|FALHA\|GRAVE\|Error" $P/logs/final.log | cut -c1-200; [ $R = 0 ] || exit 1
mkdir -p "$O"; cp $P/final/${V}_master.mp4 "$O/VIDEO_FINAL.mp4"; cp $P/final/${V}_pt-BR.srt "$O/legendas.srt"; cp $P/roteiro/roteiro.md "$O/"; cmp $P/final/${V}_master.mp4 "$O/VIDEO_FINAL.mp4" && echo "entregue em $2"
printf '# Estado: %s\n\n- **Último passo válido:** final conferido e entregue em %s.\n- **Próximo comando:** nenhum; publicar é decisão do usuário.\n' $V "$(date +%d/%m/%Y)" > $P/logs/estado.md

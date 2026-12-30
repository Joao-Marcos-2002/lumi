# Render final, conferência e entrega. Uso: fecha.sh VIDEO PASTA_DE_ENTREGA
# Não registra portões: P1, P2 e P3 são registrados antes, um a um, com o que foi conferido (lume.py portao). Sem eles o final não roda. Nada é publicado.
. "$(dirname "${BASH_SOURCE[0]}")/_amb.sh"
cd $R/projeto; V=$1; P=../videos/$V; O="$R/entregas/$2"
$PY lume.py final $V > $P/logs/final.log 2>&1; R=$?; echo "$V saida $R, OKs: $(grep -c '^OK' $P/logs/final.log)"; grep "AVISO\|FALHA\|GRAVE\|Error\|BLOQUEIO\|faltam portoes\|mudou depois\|SEGURADO" $P/logs/final.log | grep -v "AVISO afirmacao" | cut -c1-200
[ $R = 0 ] || exit 1
# Capa e textos de publicação ficam com o dono: não são feitos nem entregues.
[ -f $P/final/publicacao.md ] && sed -i "s/Situação:.*/Situação: vídeo final pronto em $(date +%d\\/%m\\/%Y); não publicado./" $P/final/publicacao.md && { grep -q '^\*\*Voz:' $P/final/publicacao.md || printf '\n**Voz:** ElevenLabs, voz Will, gerada com a assinatura Starter ativa.\n' >> $P/final/publicacao.md; }
mkdir -p "$O"; cp $P/final/${V}_master.mp4 "$O/VIDEO_FINAL.mp4"; cp $P/final/${V}_pt-BR.srt "$O/legendas.srt"; cp $P/roteiro/roteiro.md "$O/"; cmp $P/final/${V}_master.mp4 "$O/VIDEO_FINAL.mp4" && echo "entregue em $2"
printf '# Estado: %s\n\n- **Último passo válido:** final conferido e entregue em %s.\n- **Próximo comando:** nenhum; publicar é decisão do usuário.\n' $V "$(date +%d/%m/%Y)" > $P/logs/estado.md

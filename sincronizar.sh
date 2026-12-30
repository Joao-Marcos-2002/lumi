#!/usr/bin/env bash
# Troca de aprendizados entre maquinas. Mostra so o que e novo.
#   bash sincronizar.sh baixar              baixa, junta e mostra os aprendizados novos das outras maquinas
#   bash sincronizar.sh enviar "mensagem"   confere segredos, grava, junta com o que chegou e envia
# Uma vez por maquina: git config lume.maquina NOME
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1
M=$(git config lume.maquina) || { echo 'FALTA: git config lume.maquina NOME (apelido curto, sem nome de pessoa)'; exit 1; }
LIDO="$(git rev-parse --git-dir)/lume_lido"
junta () {
  git pull -q --rebase --autostash origin main && [ -z "$(git ls-files -u)" ] && return 0
  echo "CONFLITO: juntar pelas regras de aprendizados/LEIA.md, sem descartar nenhum lado:"; git diff --name-only --diff-filter=U
  echo 'Depois: git add ARQUIVOS; se houver rebase aberto, GIT_EDITOR=true git rebase --continue; e rodar este comando de novo.'; return 1; }
novos () {
  A=$(cat "$LIDO" 2>/dev/null); H=$(git rev-parse HEAD); git cat-file -e "$A^{commit}" 2>/dev/null || A=$(git hash-object -t tree /dev/null)
  n=0; while IFS= read -r f; do case "$f" in ''|*/LEIA.md|*_"$M"_*) continue;; esac; n=$((n+1)); echo "== $f"; cat "$f"; done < <(git -c core.quotepath=off diff --name-only --diff-filter=AMR "$A" "$H" -- aprendizados)
  echo "Aprendizados novos de outras maquinas: $n"
  [ -f "$LIDO" ] && git -c core.quotepath=off diff --name-only "$A" "$H" -- '*.md' projeto preferencias ':!aprendizados' | sed 's/^/mudou: /' | head -30
  echo "$H" > "$LIDO"; }
case "$1" in
 baixar) junta && novos;;
 enviar) [ -n "$2" ] || { echo 'FALTA a mensagem'; exit 1; }
  [ -z "$(git ls-files -u)" ] || { echo 'Ha conflito aberto: resolver antes.'; exit 1; }
  git add -A
  if git diff --cached | grep '^+' | grep -qE 'sk_[A-Za-z0-9]{16}|AIza[A-Za-z0-9_-]{20}|gh[pousr]_[A-Za-z0-9]{20}|BEGIN [A-Z ]*PRIVATE KEY|C:[\\/]Users[\\/]'; then git reset -q; echo 'PARADO: parece haver chave ou caminho pessoal no que seria enviado. Nada foi enviado.'; exit 1; fi
  git diff --cached --quiet || git commit -q -m "$2" || exit 1
  junta && novos && git push -q origin HEAD:main && echo "Enviado: $(git log -1 --format='%h %s')";;
 *) sed -n 2,5p "$0";;
esac

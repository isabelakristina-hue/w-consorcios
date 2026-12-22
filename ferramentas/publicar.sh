#!/usr/bin/env bash
# Coloca no ar a versão aprovada (rodar só depois do "pode publicar" da Isabela).
# 1) leva main para producao   2) copia o conteúdo de site/ para a raiz da branch hostinger,
# que é a branch publicada pela Hostinger em public_html.
set -euo pipefail
cd "$(dirname "$0")/.."
git fetch origin main producao hostinger
git push origin origin/main:refs/heads/producao
tmp=$(mktemp -d)
git worktree add -q "$tmp" origin/hostinger
git -C "$tmp" rm -rq --ignore-unmatch .
git archive origin/main site | tar -x -C "$tmp" --strip-components=1
git -C "$tmp" add -A
if git -C "$tmp" diff --cached --quiet; then echo "hostinger já está em dia"; else
  git -C "$tmp" commit -qm "Publica versão $(cut -d' ' -f1 "$tmp/versao.txt")"
  git -C "$tmp" push -q origin HEAD:refs/heads/hostinger
fi
git worktree remove --force "$tmp"
echo "no ar: $(git show origin/main:site/versao.txt)"

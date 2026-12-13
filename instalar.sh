#!/usr/bin/env bash
# Instala as skills de design no Claude Code (pasta ~/.claude/skills).
#
#   ./instalar.sh            instala tudo
#   ./instalar.sh imagem     só imagem, marca e apresentação
#   ./instalar.sh video      só vídeo e animação
#   ./instalar.sh lista      mostra o que vem, sem instalar nada
#
# Cada skill é baixada do repositório do autor original (veja fontes.txt).
# Rodar de novo atualiza tudo. A versão que você já tinha vai para
# ~/.claude/skills-backup/, nada é apagado.

set -eu

AQUI="$(cd "$(dirname "$0")" && pwd)"
FONTES="$AQUI/fontes.txt"
DESTINO="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
GRUPO="${1:-tudo}"
[ "$GRUPO" = "vídeo" ] && GRUPO=video

# Linhas de fontes.txt do grupo pedido, no formato grupo|repo|pasta|nome
selecionadas() {
  awk -F'|' -v g="$GRUPO" '
    /^[[:space:]]*#/ || NF < 4 { next }
    { for (i = 1; i <= 4; i++) gsub(/^[[:space:]]+|[[:space:]]+$/, "", $i) }
    g == "tudo" || g == "lista" || $1 == g { print $1 "|" $2 "|" $3 "|" $4 }
  ' "$FONTES"
}

case "$GRUPO" in
  tudo|imagem|video) ;;
  lista)
    selecionadas | awk -F'|' '{
      fonte = ($2 == "local") ? "este repositório" : "github.com/" $2
      printf "  %-7s %-26s %s\n", $1, $4, fonte
    }'
    exit 0 ;;
  -h|--help|ajuda)
    sed -n '2,11p' "$0" | sed 's/^# \{0,1\}//'
    exit 0 ;;
  *)
    echo "Não conheço \"$GRUPO\". Use: tudo, imagem, video ou lista." >&2
    exit 1 ;;
esac

if ! command -v git >/dev/null 2>&1; then
  echo "Precisa do git. No Mac: xcode-select --install   No Windows: git-scm.com" >&2
  exit 1
fi

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
BACKUP="$HOME/.claude/skills-backup/$(date +%Y-%m-%d_%H%M%S)"
mkdir -p "$DESTINO"
selecionadas > "$TMP/lista"

ok=0
falhas=0
guardadas=0

# Baixa só as pastas necessárias de um repositório.
baixar() { # repo pasta-temporária caminhos...
  repo="$1"; dir="$2"; shift 2
  url="https://github.com/$repo.git"
  for c in "$@"; do
    if [ "$c" = "." ]; then
      git clone --quiet --depth 1 "$url" "$dir"
      return $?
    fi
  done
  if git clone --quiet --depth 1 --filter=blob:none --sparse "$url" "$dir" 2>/dev/null &&
     git -C "$dir" sparse-checkout set "$@" 2>/dev/null; then
    return 0
  fi
  rm -rf "$dir"   # git antigo, sem sparse-checkout: baixa o repositório inteiro
  git clone --quiet --depth 1 "$url" "$dir"
}

instalar() { # pasta-de-origem nome
  origem="$1"; nome="$2"; alvo="$DESTINO/$nome"
  if [ ! -f "$origem/SKILL.md" ]; then
    echo "  ✗ $nome: a pasta não está mais lá (o autor pode ter mudado de lugar)"
    falhas=$((falhas + 1))
    return 0
  fi
  guardou=0
  if [ -e "$alvo" ] || [ -L "$alvo" ]; then
    mkdir -p "$BACKUP"
    mv "$alvo" "$BACKUP/$nome"
    guardou=1
  fi
  mkdir -p "$alvo"
  if ! cp -R "$origem/." "$alvo/" 2>"$TMP/erro"; then
    rm -rf "$alvo"
    [ "$guardou" -eq 1 ] && mv "$BACKUP/$nome" "$alvo"   # devolve a versão que já estava
    echo "  ✗ $nome: não consegui copiar ($(tail -1 "$TMP/erro" | sed 's/.*: //'))"
    falhas=$((falhas + 1))
    return 0
  fi
  rm -rf "$alvo/.git"
  guardadas=$((guardadas + guardou))
  echo "  ✓ $nome"
  ok=$((ok + 1))
}

echo "Instalando em $DESTINO"

awk -F'|' '$2 == "local" { print $3 "|" $4 }' "$TMP/lista" > "$TMP/locais"
if [ -s "$TMP/locais" ]; then
  echo "→ deste repositório"
  while IFS='|' read -r pasta nome; do
    instalar "$AQUI/$pasta" "$nome"
  done < "$TMP/locais"
fi

repos=$(awk -F'|' '$2 != "local" { print $2 }' "$TMP/lista" | awk '!visto[$0]++')
for repo in $repos; do
  echo "→ github.com/$repo"
  awk -F'|' -v r="$repo" '$2 == r { print $3 "|" $4 }' "$TMP/lista" > "$TMP/itens"
  caminhos=$(awk -F'|' '{ print $1 }' "$TMP/itens" | awk '!visto[$0]++')
  dir="$TMP/$(echo "$repo" | tr '/' '_')"
  # shellcheck disable=SC2086
  if ! baixar "$repo" "$dir" $caminhos; then
    n=$(wc -l < "$TMP/itens" | tr -d ' ')
    echo "  ✗ não consegui baixar (sem internet ou o repositório mudou); $n skill(s) ficaram de fora"
    falhas=$((falhas + n))
    continue
  fi
  while IFS='|' read -r pasta nome; do
    instalar "$dir/$pasta" "$nome"
  done < "$TMP/itens"
done

# Programas que as skills usam e que não estão nesta máquina
faltando=""
if [ "$GRUPO" != "imagem" ]; then
  if ! command -v node >/dev/null 2>&1; then
    faltando="$faltando\n  • Node.js 22 ou mais novo (vídeo): nodejs.org"
  else
    v=$(node -v | sed 's/^v//; s/\..*//')
    if [ "$v" -lt 22 ] 2>/dev/null; then
      faltando="$faltando\n  • Node.js 22 ou mais novo (vídeo): você tem $(node -v), atualize em nodejs.org"
    fi
  fi
  if ! command -v ffmpeg >/dev/null 2>&1; then
    faltando="$faltando\n  • FFmpeg (vídeo): no Mac, brew install ffmpeg"
  fi
fi
if [ "$GRUPO" != "video" ]; then
  if ! command -v python3 >/dev/null 2>&1 && ! command -v python >/dev/null 2>&1; then
    faltando="$faltando\n  • Python 3 (slides e PowerPoint): python.org"
  fi
fi

echo
if [ "$falhas" -gt 0 ]; then
  echo "Pronto: $ok skill(s) instalada(s), $falhas com problema (veja os ✗ acima)."
else
  echo "Pronto: $ok skill(s) instalada(s)."
fi
if [ "$guardadas" -gt 0 ]; then
  echo "As $guardadas que você já tinha foram guardadas em $BACKUP"
fi
if [ -n "$faltando" ]; then
  printf "\nAinda falta instalar nesta máquina:%b\n" "$faltando"
fi
echo
echo "Feche e abra o Claude Code de novo para ele enxergar as skills."

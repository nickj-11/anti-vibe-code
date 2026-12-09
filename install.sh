#!/usr/bin/env bash
# Anti-Vibe-Code kit installer.
# Copies the bundled skills into <dest>/skills and the always-on rule into <dest>/rules.
# No network, no sudo, never deletes: anything it replaces is moved to a dated backup folder.
# Works with the bash 3.2 that ships on macOS.
set -euo pipefail

KIT_DIR="$(cd "$(dirname "$0")" && pwd)"
DEST="${HOME}/.claude"
DRY_RUN=0
FORCE=0
WITH_RULE=1
ONLY=""

usage() {
  cat <<'EOF'
Usage: ./install.sh [options]

  --dest DIR      Where Claude Code reads config. Default: ~/.claude (every project).
                  Use ./.claude to install into one project only.
  --dry-run       Show what would happen. Changes nothing.
  --force         Replace skills that already exist (old copy is backed up first).
                  Without it, existing skills are left alone and listed as skipped.
  --no-rule       Skip the short always-on rule (rules/anti-vibe-code.md).
  --only a,b,c    Install only these skills (names as in ./skills).
  --list          List the bundled skills and exit.
  -h, --help      This help.
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    --dest) DEST="${2:?--dest needs a folder}"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    --force) FORCE=1; shift ;;
    --no-rule) WITH_RULE=0; shift ;;
    --only) ONLY=",${2:?--only needs names},"; shift 2 ;;
    --list) ls -1 "$KIT_DIR/skills"; exit 0 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
done

STAMP="$(date +%Y%m%d-%H%M%S)"
BACKUP="$DEST/.anti-vibe-backup-$STAMP"
installed=0; skipped=0; replaced=0

run() {
  if [ "$DRY_RUN" -eq 1 ]; then echo "  would: $*"; else "$@"; fi
}

backup() { # $1 = path to move aside
  run mkdir -p "$BACKUP/$(dirname "${1#$DEST/}")"
  run mv "$1" "$BACKUP/${1#$DEST/}"
}

echo "Anti-Vibe-Code kit -> $DEST"
[ "$DRY_RUN" -eq 1 ] && echo "(dry run: nothing will change)"
run mkdir -p "$DEST/skills"

for src in "$KIT_DIR"/skills/*/; do
  name="$(basename "$src")"
  if [ -n "$ONLY" ] && [ "${ONLY#*,$name,}" = "$ONLY" ]; then continue; fi
  target="$DEST/skills/$name"
  replacing=0
  if [ -e "$target" ]; then
    if diff -rq "$src" "$target" >/dev/null 2>&1; then
      echo "  same     $name"; skipped=$((skipped + 1)); continue
    fi
    if [ "$FORCE" -eq 0 ]; then
      echo "  skipped  $name (you already have a different copy; --force replaces it, with a backup)"
      skipped=$((skipped + 1)); continue
    fi
    backup "$target"
    replacing=1
  fi
  run cp -R "$src" "$target"
  if [ "$replacing" -eq 1 ]; then
    echo "  replaced $name"; replaced=$((replaced + 1))
  else
    echo "  added    $name"; installed=$((installed + 1))
  fi
done

if [ "$WITH_RULE" -eq 1 ]; then
  run mkdir -p "$DEST/rules"
  rule="$DEST/rules/anti-vibe-code.md"
  if [ -e "$rule" ] && ! cmp -s "$KIT_DIR/rules/anti-vibe-code.md" "$rule"; then backup "$rule"; fi
  run cp "$KIT_DIR/rules/anti-vibe-code.md" "$rule"
  echo "  rule     rules/anti-vibe-code.md (always on, one page)"
fi

echo
echo "Done: $installed added, $replaced replaced, $skipped left as they were."
[ "$replaced" -gt 0 ] && [ "$DRY_RUN" -eq 0 ] && echo "Old copies are in $BACKUP"
echo "Start a new Claude Code session so it picks up the new skills and rule."

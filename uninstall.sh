#!/usr/bin/env bash
# Removes what install.sh added, but only where the installed copy still matches the kit.
# Anything you changed after installing is left in place and listed.
set -euo pipefail

KIT_DIR="$(cd "$(dirname "$0")" && pwd)"
DEST="${1:-$HOME/.claude}"

for src in "$KIT_DIR"/skills/*/; do
  name="$(basename "$src")"
  target="$DEST/skills/$name"
  [ -e "$target" ] || continue
  if diff -rq "$src" "$target" >/dev/null 2>&1; then
    rm -rf "$target"; echo "  removed  $name"
  else
    echo "  kept     $name (differs from the kit, so it may be yours)"
  fi
done

rule="$DEST/rules/anti-vibe-code.md"
if [ -e "$rule" ] && cmp -s "$KIT_DIR/rules/anti-vibe-code.md" "$rule"; then
  rm "$rule"; echo "  removed  rules/anti-vibe-code.md"
fi
echo "Backups made by install.sh (if any) are in $DEST/.anti-vibe-backup-*"

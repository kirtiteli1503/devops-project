#!/usr/bin/env bash
# Simple backup + cleanup script.
#
# Usage: ./backup.sh <folder-to-back-up> <backup-folder> [days-to-keep]
# Example: ./backup.sh ~/my-app ~/backups 7

set -euo pipefail   # stop on errors, undefined variables, and failed pipes

SOURCE="${1:-}"
DEST="${2:-}"
KEEP_DAYS="${3:-7}"

# 1. Check the inputs
if [[ -z "$SOURCE" || -z "$DEST" ]]; then
  echo "Usage: $0 <folder-to-back-up> <backup-folder> [days-to-keep]"
  exit 1
fi
if [[ ! -d "$SOURCE" ]]; then
  echo "Error: source folder '$SOURCE' does not exist."
  exit 1
fi

mkdir -p "$DEST"

# 2. Create the backup, named with the date and time
NAME="$(basename "$SOURCE")"
STAMP="$(date +%Y-%m-%d_%H-%M-%S)"
FILE="$DEST/${NAME}_${STAMP}.tar.gz"

echo "[$(date +%T)] Backing up '$SOURCE' ..."
tar -czf "$FILE" -C "$(dirname "$SOURCE")" "$NAME"
echo "[$(date +%T)] Created: $FILE ($(du -h "$FILE" | cut -f1))"

# 3. Delete backups older than KEEP_DAYS days
echo "[$(date +%T)] Removing backups older than $KEEP_DAYS days ..."
find "$DEST" -name "${NAME}_*.tar.gz" -type f -mtime +"$KEEP_DAYS" -print -delete

echo "[$(date +%T)] Done. Backups now in $DEST:"
ls -1 "$DEST"

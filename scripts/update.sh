#!/usr/bin/env bash
# update.sh — obnoví snímky z pipeline, přegeneruje CHANGES.md a STAV.md.
# Ticho = beze změny (rc 0). Chyba = rc 2 s popisem na stdout.
set -uo pipefail

REPO="${NKOD_REPO:-/home/ubuntu/projects/30_nkod}"
SRC="${NKOD_SRC:-/home/ubuntu/projects/04_crawls/10_data.gov.cz}"
LOG_DIR="${NKOD_LOG_DIR:-/home/ubuntu/.hermes/profiles/lucy/logs}"
LOG="$LOG_DIR/nkod_repo_refresh.log"
mkdir -p "$LOG_DIR" "$REPO/data/snapshots" "$REPO/data/changes"

ts() { date -Iseconds; }

if [ ! -d "$SRC" ]; then
  echo "CHYBA: zdrojova slozka $SRC neexistuje"
  exit 2
fi

# Stav pred obnovou: podle nej se rozhoduje, zda je co oznamovat.
# Pocita se PRED kopii, jinak novy snimek zmizi ve stejnem poctu.
pred_stav=$( [ -f "$REPO/STAV.md" ] && grep -m1 "Stav datových cest" "$REPO/STAV.md" || true )
pred_snimku=$(ls "$REPO"/data/snapshots/snapshot_*.json 2>/dev/null | wc -l)

if [ -f "$SRC/apps.csv" ]; then
  cp -f "$SRC/apps.csv" "$REPO/data/apps.csv"
fi
cp -f "$SRC"/snapshot_*.json "$REPO/data/snapshots/" 2>/dev/null
cp -f "$SRC"/changes_*.json  "$REPO/data/changes/"  2>/dev/null

cd "$REPO" || { echo "CHYBA: repo $REPO neexistuje"; exit 2; }

if ! out=$(/usr/bin/python3 scripts/build_changes.py 2>&1); then
  echo "CHYBA generatoru: $out" | tee -a "$LOG"
  exit 2
fi
echo "$(ts) $out" >> "$LOG"

if ! out2=$(/usr/bin/python3 scripts/stav_zdroje.py 2>&1); then
  echo "CHYBA mereni stavu: $out2" | tee -a "$LOG"
  exit 2
fi
echo "$(ts) $out2" >> "$LOG"

po_stav=$( [ -f STAV.md ] && grep -m1 "Stav datových cest" STAV.md || true )
po_snimku=$(ls data/snapshots/snapshot_*.json 2>/dev/null | wc -l)
oznamit=0
[ "$po_snimku" != "$pred_snimku" ] && oznamit=1
[ "$po_stav" != "$pred_stav" ] && oznamit=1

git add -A
if git diff --cached --quiet; then
  echo "$(ts) beze zmeny" >> "$LOG"
  exit 0
fi

if ! git commit -q -m "snimek $(date +%Y-%m-%d): $out" 2>>"$LOG"; then
  echo "CHYBA: commit selhal, viz $LOG"
  exit 2
fi
if ! git push -q origin main 2>>"$LOG"; then
  echo "CHYBA: push selhal (token?), viz $LOG"
  exit 2
fi

soubory=$(git show --stat --oneline HEAD | tail -1)
echo "$(ts) push ok: $soubory" >> "$LOG"
# Ticho v chatu, kdyz se zmenilo jen razitko mereni: repo zije, ale neni co rict.
[ "$oznamit" = "1" ] || exit 0
echo "NKOD aplikace aktualizovano: $(git log -1 --format=%s). $soubory"

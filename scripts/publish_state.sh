#!/usr/bin/env bash
# Jedan force-push commit po krugu na granu `state` (istorija ne raste).
# Upis prolazi samo ako je na grani i dalje ono stanje koje je ovaj krug vratio (.state_base iz scripts/restore_state.sh);
# prazan .state_base znaci "grana ne sme da postoji". Tako prazno ili zastarelo stanje ne moze da pregazi istoriju.
# Token se nikad ne stampa; nema `set -x`.
set -euo pipefail
[ -f .state_base ] || { echo "::error::nema .state_base (stanje nije vraceno), ne objavljujem"; exit 1; }
BASE="$(cat .state_base)"
cd _state
rm -rf .git
git init -q -b state
git config user.name "sentinel-bot"
git config user.email "sentinel-bot@users.noreply.github.com"
git add -A
git commit -q -m "state $(date -u +%Y-%m-%dT%H:%M:%SZ)"
URL="${PUSH_URL:-https://x-access-token:${GITHUB_TOKEN}@github.com/${GITHUB_REPOSITORY}.git}"
git push -q --force-with-lease="refs/heads/state:$BASE" "$URL" HEAD:refs/heads/state
echo "stanje objavljeno"
if [ "${BACKUP_HOUR:-$(date -u +%H)}" = "03" ]; then  # tri rezervne kopije u krug, po jedna dnevno
  git push -q --force "$URL" "HEAD:refs/heads/state-backup-$(( $(date -u +%-j) % 3 ))" || echo "rezervna kopija nije uspela"
fi

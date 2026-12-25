#!/usr/bin/env bash
# Jednokratan oporavak istorije obrisane 2026-12-19. Kad je istorija vracena (T0 laboratorije je opet 2026-10-07), ne radi nista.
set -euo pipefail
T0="$(grep -oE '"t0_ms": *[0-9]+' _state/lab/meta.json 2>/dev/null | grep -oE '[0-9]+$' || echo 0)"
if [ "$T0" -lt 1797000000000 ]; then exit 0; fi
git ls-remote --exit-code --heads origin arhiva-stanje-2026-12-19 >/dev/null 2>&1 || { echo "nema grane sa arhivom"; exit 0; }
git fetch -q --depth=1 origin arhiva-stanje-2026-12-19
rm -rf _arhiva && mkdir _arhiva
git archive FETCH_HEAD | tar -x -C _arhiva
python scripts/oporavi_stanje.py _arhiva _state
rm -rf _arhiva

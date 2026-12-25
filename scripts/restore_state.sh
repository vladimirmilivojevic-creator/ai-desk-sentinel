#!/usr/bin/env bash
# Vraca stanje iz orphan grane `state` u ./_state. Prazno stanje sme da krene SAMO ako je server odgovorio da grana ne postoji.
# 2026-12-19: mreza je visila 5 minuta, skripta je to protumacila kao "grana ne postoji" i krug je prazno stanje upisao preko 72 dana istorije.
# Zato svaka greska mreze sada prekida krug (sledeci ide za 5 minuta), a SHA vracenog stanja se pamti za scripts/publish_state.sh.
set -euo pipefail
mkdir -p _state
rm -f .state_base
for i in 1 2 3; do
  code=0
  timeout 45 git ls-remote --exit-code --heads origin state >/dev/null 2>&1 || code=$?
  if [ "$code" -eq 2 ]; then  # 2 = server je odgovorio, ali grane nema
    : > .state_base
    echo "grana state ne postoji, krece prazno stanje"
    exit 0
  fi
  if [ "$code" -eq 0 ] && timeout 90 git fetch -q --depth=1 origin state; then
    git archive FETCH_HEAD | tar -x -C _state
    git rev-parse FETCH_HEAD > .state_base
    echo "stanje vraceno ($(ls _state | wc -l) stavki)"
    exit 0
  fi
  echo "pokusaj $i nije uspeo (kod $code)"
  sleep "${RETRY_SLEEP:-$((i * 5))}"
done
echo "::error::stanje nije dostupno, krug se prekida da se istorija ne prepise praznim stanjem"
exit 1

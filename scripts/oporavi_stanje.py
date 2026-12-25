"""Spaja istoriju izgubljenu 2026-12-19 (grana arhiva-stanje-2026-12-19) sa sadasnjim stanjem.
Upotreba: python scripts/oporavi_stanje.py <arhiva> <stanje>. Menja <stanje> na mestu.

Moze da se pokrene vise puta: spaja po kljucu, pa drugi put nema sta da doda. Lab/meta.json se upisuje poslednji, jer po njemu
korak u sentinel.yml zna da je posao gotov. Rezultati pravila se ne spajaju: lab/forward.py ih sam ponovo racuna od T0."""
import json
import os
import sys


def load(root, rel, default):
    try:
        with open(os.path.join(root, rel), encoding="utf-8") as f:
            return json.load(f)
    except OSError:
        return default


def save(root, rel, obj):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".tmp", "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(path + ".tmp", path)


def by_key(old, new, key):
    """Stari i novi redovi, svaki jednom, po redosledu kljuca. Kad postoje oba, ostaje stari (na granici brisanja je potpuniji)."""
    rows = {key(r): r for r in new}
    rows.update({key(r): r for r in old})
    return [rows[k] for k in sorted(rows)]


def merge_jsonl(old_root, root, rel):
    def read(r):
        try:
            with open(os.path.join(r, rel), encoding="utf-8") as f:
                return [ln for ln in f.read().splitlines() if ln.strip()]
        except OSError:
            return []
    rows = by_key(read(old_root), read(root), lambda ln: json.loads(ln)["t"])
    path = os.path.join(root, rel)
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as f:
        f.writelines(r + "\n" for r in rows)
    os.replace(path + ".tmp", path)
    return len(rows)


def recover(old, root):
    old_meta, meta = load(old, "lab/meta.json", {}), load(root, "lab/meta.json", {})
    if not old_meta.get("t0_ms") or meta.get("t0_ms", 0) <= old_meta["t0_ms"]:
        return {"skipped": "stanje vec ima staru istoriju"}
    out = {rel: merge_jsonl(old, root, rel) for rel in ("lab/features.jsonl", "data/panel_inst.jsonl", "data/panel_global.jsonl")}
    for rel, default, key in (("lab/history.json", [], lambda r: r[0]), ("data/history.json", [], lambda r: r["t"]),
                              ("jumps/events.json", [], lambda r: (r["t_ms"], r["id"])), ("listings/events.json", [], lambda r: (r["t_ms"], r["id"]))):
        rows = by_key(load(old, rel, default), load(root, rel, default), key)
        save(root, rel, rows)
        out[rel] = len(rows)
    seen_old, seen = load(old, "listings/seen.json", {}), load(root, "listings/seen.json", {})
    save(root, "listings/seen.json", {k: sorted(set(seen_old.get(k, [])) | set(seen.get(k, []))) for k in {**seen_old, **seen}})
    ic_old, ic = load(old, "ic/ic.json", {}), load(root, "ic/ic.json", {})
    save(root, "ic/ic.json", dict(ic or ic_old, daily={**ic.get("daily", {}), **ic_old.get("daily", {})}))
    tr_old, tr = load(old, "data/trump_events.json", {}), load(root, "data/trump_events.json", {})
    save(root, "data/trump_events.json", dict(tr, events={**tr_old.get("events", {}), **tr.get("events", {})}))
    sg_old, sg = load(old, "signals.json", {}), load(root, "signals.json", {})
    closed = by_key(sg_old.get("closed", []), sg.get("closed", []), lambda r: (r["ts"], r["id"], r["key"]))  # jedan dogadjaj daje signal za vise instrumenata
    save(root, "signals.json", {"open": sg.get("open", []), "closed": closed, "last": {**sg_old.get("last", {}), **sg.get("last", {})}})
    out["signals.json"] = len(closed)
    for rel in ("lab/daily.json", "lab/extended.json"):  # izvedeni rezultati od pogresnog T0: laboratorija ih pravi iznova
        if os.path.exists(os.path.join(root, rel)):
            os.remove(os.path.join(root, rel))
    save(root, "lab/meta.json", {"t0_ms": old_meta["t0_ms"], "t0_utc": old_meta["t0_utc"]})
    return out


if __name__ == "__main__":
    print("oporavak:", json.dumps(recover(sys.argv[1], sys.argv[2]), ensure_ascii=False))

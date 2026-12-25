"""Vracanje, objava i oporavak stanja (scripts/restore_state.sh, publish_state.sh, oporavi_stanje.py), sa lokalnim git repoom umesto GitHub-a.
Povod: 2026-12-19 je greska mreze protumacena kao "grana ne postoji", pa je prazno stanje upisano preko 72 dana istorije."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import oporavi_stanje as O  # noqa: E402

BASH = shutil.which("bash")
try:
    HAS_BASH = bool(BASH) and subprocess.run([BASH, "-c", "git --version && timeout 5 true"], capture_output=True, timeout=30).returncode == 0
except (OSError, subprocess.SubprocessError):
    HAS_BASH = False


@unittest.skipUnless(HAS_BASH, "nema bash-a sa git-om")
class StateScriptTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(self.tmp.cleanup)
        self.remote, self.work = (os.path.join(self.tmp.name, x).replace("\\", "/") for x in ("remote.git", "work"))
        self.git(self.tmp.name, "init", "-q", "--bare", "remote.git")
        os.mkdir(self.work)
        self.git(self.work, "init", "-q")
        self.git(self.work, "remote", "add", "origin", self.remote)

    def git(self, cwd, *a):
        return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()

    def sh(self, name, **env):
        with open(os.path.join(ROOT, "scripts", name), encoding="utf-8") as f:
            return subprocess.run([BASH, "-c", f.read()], cwd=self.work, env={**os.environ, "PUSH_URL": self.remote, "RETRY_SLEEP": "0", "BACKUP_HOUR": "xx", **env}, capture_output=True, text=True).returncode

    def put(self, text):
        os.makedirs(os.path.join(self.work, "_state"), exist_ok=True)
        with open(os.path.join(self.work, "_state", "a.txt"), "w") as f:
            f.write(text)

    def published(self, ref="state"):
        return self.git(self.remote, "show", ref + ":a.txt")

    def wipe(self):
        shutil.rmtree(os.path.join(self.work, "_state"), onerror=lambda fn, p, _: (os.chmod(p, 0o700), fn(p)))

    def start(self):
        self.assertEqual(self.sh("restore_state.sh"), 0)  # grana jos ne postoji: prazno stanje je u redu
        self.put("istorija")
        self.assertEqual(self.sh("publish_state.sh"), 0)
        self.wipe()

    def test_round_trip_and_backup(self):
        self.start()
        self.assertEqual(self.sh("restore_state.sh"), 0)
        with open(os.path.join(self.work, "_state", "a.txt")) as f:
            self.assertEqual(f.read(), "istorija")
        self.put("istorija 2")
        self.assertEqual(self.sh("publish_state.sh", BACKUP_HOUR="03"), 0)
        self.assertEqual(self.published(), "istorija 2")
        self.assertIn("state-backup-", self.git(self.remote, "branch"))

    def test_network_failure_never_overwrites_history(self):
        self.start()
        self.git(self.work, "remote", "set-url", "origin", self.remote + "-nema")
        self.assertNotEqual(self.sh("restore_state.sh"), 0)
        self.put("prazno")
        self.assertNotEqual(self.sh("publish_state.sh"), 0)
        self.assertEqual(self.published(), "istorija")

    def test_empty_start_cannot_replace_existing_branch(self):
        self.start()
        open(os.path.join(self.work, ".state_base"), "w").close()  # kao da je krug mislio da grana ne postoji
        self.put("prazno")
        self.assertNotEqual(self.sh("publish_state.sh"), 0)
        self.assertEqual(self.published(), "istorija")


class RecoverTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.old, self.new = (os.path.join(self.tmp.name, x) for x in ("old", "new"))

        def make(root, t0, ts):
            O.save(root, "lab/meta.json", {"t0_ms": t0, "t0_utc": "T%d" % t0, "last_bar": 9})
            for rel in ("lab/features.jsonl", "data/panel_inst.jsonl", "data/panel_global.jsonl"):
                os.makedirs(os.path.dirname(os.path.join(root, rel)), exist_ok=True)
                with open(os.path.join(root, rel), "w") as f:
                    f.writelines(json.dumps({"t": t, "od": t0}) + "\n" for t in ts)
            O.save(root, "jumps/events.json", [{"id": "e%d" % t, "t_ms": t} for t in ts])
            O.save(root, "signals.json", {"open": [{"id": "o%d" % t0}], "closed": [{"id": "s%d" % t, "ts": t, "key": k} for t in ts for k in ("SP500", "NASDAQ")], "last": {}})
            O.save(root, "ic/ic.json", {"daily": {str(t): {} for t in ts}})
        make(self.old, 100, [1, 2, 3])
        make(self.new, 200, [3, 4])
        O.save(self.new, "lab/daily.json", {"asof": "danas"})

    def test_merges_once_and_keeps_both_sides(self):
        self.assertEqual(O.recover(self.old, self.new)["jumps/events.json"], 4)
        with open(os.path.join(self.new, "data", "panel_inst.jsonl")) as f:
            self.assertEqual([(r["t"], r["od"]) for r in map(json.loads, f)], [(1, 100), (2, 100), (3, 100), (4, 200)])
        self.assertEqual(O.load(self.new, "lab/meta.json", None), {"t0_ms": 100, "t0_utc": "T100"})  # bez last_bar: laboratorija odmah racuna ponovo
        sg = O.load(self.new, "signals.json", None)
        self.assertEqual((sg["open"], len(sg["closed"])), ([{"id": "o200"}], 8))
        self.assertEqual(len(O.load(self.new, "ic/ic.json", None)["daily"]), 4)
        self.assertFalse(os.path.exists(os.path.join(self.new, "lab", "daily.json")))
        self.assertIn("skipped", O.recover(self.old, self.new))


if __name__ == "__main__":
    unittest.main()

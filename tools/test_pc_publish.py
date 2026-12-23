"""Tests for the safe reset in tools/pc_publish.ps1 (item 41, 23 Dec 2026): python3 tools/test_pc_publish.py
Needs PowerShell (pwsh, or PWSH=/path/to/pwsh); works in a small made-up repository, never the real one."""
import glob, os, re, shutil, subprocess, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
# Windows git may turn line endings round; the made-up repository keeps them as written
os.environ.update(GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="core.autocrlf", GIT_CONFIG_VALUE_0="false")
PWSH = os.environ.get("PWSH") or shutil.which("pwsh") or shutil.which("powershell")
SCRIPT = open(os.path.join(HERE, "pc_publish.ps1"), encoding="utf-8-sig").read()
FUNCS = SCRIPT[SCRIPT.index("$Generated ="):SCRIPT.index("function Log($msg)")]


def git(d, *a):
    return subprocess.run(["git", "-C", d, "-c", "user.name=t", "-c", "user.email=t@t", *a], check=True, capture_output=True, text=True).stdout


@unittest.skipUnless(PWSH, "PowerShell is not here")
class Reset(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.main, self.pc, self.here = (os.path.join(self.t, x) for x in ("main", "pc", "publish"))
        os.makedirs(os.path.join(self.main, "src"))
        os.makedirs(self.here)
        git(self.main, "init", "-qb", "main")
        self.write(self.main, "src/added.json", "[1]\n")
        self.write(self.main, "src/page.py", "Dŵr\n")
        git(self.main, "add", "-A"); git(self.main, "commit", "-qm", "one")
        git(self.t, "clone", "-q", self.main, self.pc)
        self.write(self.main, "src/page.py", "Dŵr\nnewydd\n")
        self.write(self.main, "src/new.py", "main\n")
        git(self.main, "add", "-A"); git(self.main, "commit", "-qm", "two")
        git(self.pc, "fetch", "-q", "origin", "main")

    def tearDown(self):
        shutil.rmtree(self.t, ignore_errors=True)   # git files are read-only on Windows

    def write(self, d, f, s):
        with open(os.path.join(d, f), "w", encoding="utf-8") as fh:
            fh.write(s)

    def read(self, f):
        with open(os.path.join(self.pc, f), encoding="utf-8") as fh:
            return fh.read()

    def reset(self, before=""):
        code = (f"$ErrorActionPreference='Continue'; $Repo='{self.pc}'; $Here='{self.here}'; Set-Location $Repo\n"
                "function Log($m) { Add-Content (Join-Path $Here 'log') $m }\n" + FUNCS + before + "\n\"RESULT $(Reset-ToMain)\"")
        f = os.path.join(self.t, "run.ps1")
        with open(f, "w", encoding="utf-8-sig") as fh:
            fh.write(code)
        r = subprocess.run([PWSH, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", f], capture_output=True, text=True, env=dict(os.environ, DOTNET_SYSTEM_GLOBALIZATION_INVARIANT="1"))
        return re.search(r"RESULT (\w+)\s*$", r.stdout + r.stderr).group(1) == "True"

    def kept(self, pat):
        return glob.glob(os.path.join(self.here, pat))

    def on_main(self):
        self.assertEqual(git(self.pc, "rev-parse", "HEAD"), git(self.main, "rev-parse", "HEAD"))
        self.assertEqual(git(self.pc, "status", "--porcelain"), "")

    def test_clean_copy_moves_on(self):
        self.assertTrue(self.reset())
        self.on_main()
        self.assertEqual(self.kept("saved-*"), [])

    def test_generated_list_is_kept_quietly(self):
        self.write(self.pc, "src/added.json", "[1,2]\n")
        self.assertTrue(self.reset())
        self.on_main()
        self.assertEqual(len(self.kept("*-generated.patch")), 1)
        self.assertEqual(self.kept("*-by-hand.patch"), [])

    def test_change_by_hand_comes_back_exactly(self):
        self.write(self.pc, "src/page.py", "Dŵr\nŷ â ŵ ’\n")
        old = git(self.pc, "rev-parse", "HEAD").strip()
        self.assertTrue(self.reset())
        self.on_main()
        patch = self.kept("*-by-hand.patch")
        self.assertEqual(len(patch), 1)
        git(self.pc, "checkout", "-q", old)
        git(self.pc, "apply", patch[0])
        self.assertEqual(self.read("src/page.py"), "Dŵr\nŷ â ŵ ’\n")

    def test_new_file_in_the_way_is_kept(self):
        self.write(self.pc, "src/new.py", "by hand\n")
        self.assertTrue(self.reset())
        self.on_main()
        with open(self.kept("saved-files-*/src/new.py")[0]) as fh:
            self.assertEqual(fh.read(), "by hand\n")

    def test_commit_on_the_pc_is_kept(self):
        self.write(self.pc, "src/page.py", "own work\n")
        git(self.pc, "commit", "-qam", "own")
        self.assertTrue(self.reset())
        self.on_main()
        self.assertIn("own", git(self.pc, "log", "--format=%s", "-1", git(self.pc, "branch", "--list", "saved-*").strip()))

    def test_no_copy_no_reset(self):
        self.write(self.pc, "src/page.py", "by hand\n")
        self.assertFalse(self.reset(f"\n$Here = '{self.t}/nowhere'\nfunction Log($m) {{}}"))
        self.assertEqual(self.read("src/page.py"), "by hand\n")

    def test_only_twenty_generated_copies(self):
        for i in range(25):
            self.write(self.here, f"saved-changes-20260101-{i:06d}-generated.patch", "x")
        self.write(self.here, "saved-changes-20260101-000000-by-hand.patch", "x")
        self.assertTrue(self.reset())
        self.assertEqual(len(self.kept("*-generated.patch")), 20)
        self.assertEqual(len(self.kept("*-by-hand.patch")), 1)


class Script(unittest.TestCase):
    def test_one_reset_and_it_is_the_safe_one(self):
        self.assertEqual(SCRIPT.count("git reset --hard"), 1)
        self.assertNotIn("git checkout --", SCRIPT)
        self.assertLess(FUNCS.index("Save-Changes)) { return $false }"), FUNCS.index("git reset --hard"))


if __name__ == "__main__":
    unittest.main()

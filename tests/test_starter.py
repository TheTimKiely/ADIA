import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

KIT = Path(__file__).resolve().parents[1]


def run_python(script, *args, cwd=None):
    return subprocess.run([sys.executable, str(script), *map(str, args)],
                          cwd=cwd, capture_output=True, text=True, check=False)


class StarterTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.project = Path(self.temp.name) / "project"
        self.project.mkdir()

    def install(self):
        r = run_python(KIT / "install.py", self.project)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_dry_run_and_install_idempotence(self):
        r = run_python(KIT / "install.py", self.project, "--dry-run")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(list(self.project.iterdir()), [])
        self.install()
        self.install()
        self.assertTrue((self.project / ".agents/skills/capture-learning/SKILL.md").is_file())

    def test_preserve_existing_agents(self):
        existing = self.project / "AGENTS.md"
        existing.write_text("Existing instructions", encoding="utf-8")
        r = run_python(KIT / "install.py", self.project)
        self.assertEqual(r.returncode, 2)
        self.assertEqual(existing.read_text(), "Existing instructions")
        self.assertIn("AGENTS.md", r.stdout)
        self.assertTrue((self.project / "docs/wiki/index.md").is_file())

    def test_wiki_structural_fail_and_pass(self):
        self.install()
        lint = self.project / "tools/ssw_wiki_lint.py"
        r = run_python(lint)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        page = self.project / "docs/wiki/topics/unindexed.md"
        page.write_text("# Unknown\n- Status: draft\n- Scope: project\n- Reviewed: pending\n\n## Sources\n- [Bad](missing.md)\n")
        r = run_python(lint)
        self.assertEqual(r.returncode, 1)
        self.assertIn("missing direct index link", r.stderr)
        self.assertIn("missing link target", r.stderr)

    def test_unconfigured_verification_fails(self):
        self.install()
        r = run_python(self.project / "tools/ssw_verify.py")
        self.assertEqual(r.returncode, 2)
        self.assertIn("No verification commands configured", r.stderr)

    def configure(self, commands):
        (self.project / "docs/engineering/verification.json").write_text(
            json.dumps({"commands": commands}), encoding="utf-8")

    def test_verification_config_and_fail_fast(self):
        self.install()
        gate = self.project / "tools/ssw_verify.py"
        marker = self.project / "proof.txt"
        self.configure([
            {"name": "fails", "argv": ["{python}", "-c", "raise SystemExit(7)"]},
            {"name": "later", "argv": ["{python}", "-c", "from pathlib import Path; Path('proof.txt').write_text('ran')"]}
        ])
        r = run_python(gate, "--check-config")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse(marker.exists())
        r = run_python(gate)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertFalse(marker.exists())
        self.configure([
            {"name": "passes", "argv": ["{python}", "-c", "from pathlib import Path; Path('proof.txt').write_text('ran')"]}
        ])
        r = run_python(gate)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(marker.read_text(), "ran")

    @unittest.skipUnless(hasattr(Path, "symlink_to"), "Symlinks not supported")
    def test_symlink_conflict_blocks_external_write(self):
        outside = Path(self.temp.name) / "outside"
        outside.mkdir()
        try:
            (self.project / "docs").symlink_to(outside, target_is_directory=True)
        except OSError:
            self.skipTest("Symlinks unavailable without special permissions")
        r = run_python(KIT / "install.py", self.project)
        self.assertEqual(r.returncode, 2)
        self.assertEqual(list(outside.iterdir()), [])


if __name__ == "__main__":
    unittest.main()

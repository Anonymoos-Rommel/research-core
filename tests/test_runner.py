"""Exercise the actual CI entry point against isolated test directories."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class RunnerTests(unittest.TestCase):
    def test_empty_and_skipped_suites_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "tools").mkdir()
            (root / "tests").mkdir()
            runner = shutil.copy(Path(__file__).resolve().parents[1] / "tools/run_tests.py",
                                 root / "tools")
            for mode in ("empty", "skipped"):
                with self.subTest(mode=mode):
                    if mode == "skipped":
                        (root / "tests/test_skip.py").write_text(
                            "import unittest\nclass Case(unittest.TestCase):\n"
                            "    @unittest.skip('synthetic')\n    def test_skip(self): pass\n")
                    result = subprocess.run([sys.executable, "-IB", runner],
                                            capture_output=True, text=True, timeout=10)
                    self.assertEqual(result.returncode, 1)
                    self.assertIn("FAIL: no tests executed", result.stderr)

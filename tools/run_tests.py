"""CI entry point: require at least one executed, non-skipped test."""
from pathlib import Path
import sys
import unittest


def run(directory):
    suite = unittest.defaultTestLoader.discover(str(directory))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        return 1
    if result.testsRun <= len(result.skipped):
        print("FAIL: no tests executed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(run(Path(__file__).resolve().parents[1] / "tests"))

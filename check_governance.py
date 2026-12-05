"""Repeat the GitHub Actions governance step locally."""

from pathlib import Path
import sys
import unittest


def main() -> int:
    root = Path(__file__).resolve().parent
    for name in ("risk-register.csv", "ai-governance-policy.md"):
        relative_path = Path("governance") / name
        if not (root / relative_path).is_file():
            print(f"MISSING {relative_path.as_posix()}", file=sys.stderr)
            return 1
        print(f"OK {relative_path.as_posix()}", flush=True)

    suite = unittest.defaultTestLoader.discover(str(root / "tests"))
    if not suite.countTestCases():
        print("No governance tests found", file=sys.stderr)
        return 1
    return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())

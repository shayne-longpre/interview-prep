#!/usr/bin/env python
"""Run tests for a single problem."""

import argparse
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("name", help="problem name, e.g. conv2d")
    args, extra = parser.parse_known_args()

    test_dir = Path(__file__).resolve().parents[1] / "problems" / args.name / "tests"
    if not test_dir.exists():
        raise SystemExit(f"No tests found for problem {args.name}")

    cmd = ["pytest", str(test_dir), *extra]
    raise SystemExit(subprocess.call(cmd))


if __name__ == "__main__":
    main()

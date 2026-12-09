#!/usr/bin/env python3
"""Read-only wrapper around official skills-ref validation; Python 3.8+."""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", type=Path, help="Path to a skill directory")
    args = parser.parse_args()
    skill = args.skill.resolve()
    manifest = skill / "SKILL.md"
    if not manifest.is_file():
        print(f"ERROR: SKILL.md not found: {manifest}", file=sys.stderr)
        return 1
    try:
        lines = len(manifest.read_text(encoding="utf-8").splitlines())
    except (OSError, UnicodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"SKILL.md: {lines} lines", flush=True)
    if lines >= 500:
        print("WARNING: official guidance recommends fewer than 500 lines", flush=True)
    elif lines > 150:
        print("WARNING: exceeds team guideline of 150 lines", flush=True)
    validator = shutil.which("skills-ref")
    if not validator:
        print("NOT VALIDATED: skills-ref is unavailable. See https://agentskills.io/specification", file=sys.stderr)
        return 2
    try:
        result = subprocess.run([validator, "validate", str(skill)], check=False)
    except OSError as exc:
        print(f"ERROR: validator could not execute: {exc}", file=sys.stderr)
        return 2
    if result.returncode != 0:
        print("Validation failed or did not complete.", file=sys.stderr)
        return 1
    print("Format validation passed; reference links and Copilot behavior require separate review.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

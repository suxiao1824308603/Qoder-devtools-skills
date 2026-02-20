#!/usr/bin/env python3
"""Check test coverage for a Python project."""

import subprocess
import sys

def main():
    """Run pytest with coverage and report results."""
    cmd = [
        "pytest",
        "--cov=src",
        "--cov-report=term-missing",
        "--cov-fail-under=80"
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    
    if result.returncode != 0:
        print("\nCoverage check failed!")
        print(result.stderr)
        sys.exit(1)
    
    print("\nCoverage check passed!")

if __name__ == "__main__":
    main()

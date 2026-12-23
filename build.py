"""Build every versioned Mouse Input package."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
VERSIONS = ("1.21.4", "1.21.11", "26.3")


def main():
    for version in VERSIONS:
        folder = ROOT / "versions" / version
        subprocess.run([sys.executable, "build.py"], cwd=folder, check=True)


if __name__ == "__main__":
    main()

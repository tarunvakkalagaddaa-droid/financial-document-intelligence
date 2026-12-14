"""Command line: python cli.py samples/balance_sheet.txt"""
import json
import sys
from pathlib import Path

from fdi.pipeline import analyze


def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python cli.py <file> [<file> ...]")
    for path in map(Path, sys.argv[1:]):
        result = analyze(path.name, path.read_bytes())
        result.pop("text")
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

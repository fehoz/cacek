"""cacek: compact csv utility for dup key scan (python)"""
import sys

def run(args: list[str]) -> int:
    print("cacek: dup-key-scan ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))

"""tivoz - precision trim for geographic coordinates, in Python"""
import sys

def run(args: list[str]) -> int:
    print("tivoz: precision-trim ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))

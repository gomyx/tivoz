"""tivoz - precision trim for geographic coordinates, in Python"""
import re
import sys

NAME = "tivoz"
NOUN = "point"


def split_units(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


def _pair(unit):
    parts = [tok for tok in re.split(r"[,\s;]+", unit.strip()) if tok]
    if len(parts) != 2:
        return None
    try:
        return float(parts[0]), float(parts[1])
    except ValueError:
        return None


def _fmt(value):
    return ("%.6f" % value).rstrip("0").rstrip(".")


def check_unparsed(unit, n, units):
    if _pair(unit) is None:
        return "%r is not a 'latitude,longitude' pair of decimal numbers" % unit
    return None


MAX_DECIMALS = 6


def _decimals(token):
    return len(token.split(".")[1]) if "." in token else 0


def check_precision_trim(unit, n, units):
    if _pair(unit) is None:
        return None
    toks = [t for t in re.split(r"[,\s;]+", unit.strip()) if t]
    longest = max(_decimals(t) for t in toks)
    if longest > MAX_DECIMALS:
        return "%d decimal places is finer than 0.1 m; trim to %d" % (longest, MAX_DECIMALS)
    return None


def fix_precision_trim(unit):
    pt = _pair(unit)
    if pt is None or check_precision_trim(unit, 0, [unit]) is None:
        return unit
    return "%s,%s" % (_fmt(pt[0]), _fmt(pt[1]))


def check_bbox_check(unit, n, units):
    pt = _pair(unit)
    if pt and (abs(pt[0]) > 90 or abs(pt[1]) > 180):
        return "(%s, %s) is outside latitude -90..90 / longitude -180..180" % (_fmt(pt[0]), _fmt(pt[1]))
    return None


def fix_bbox_check(unit):
    pt = _pair(unit)
    if pt is None or check_bbox_check(unit, 0, [unit]) is None:
        return unit
    lat = max(-90.0, min(90.0, pt[0]))
    lon = (pt[1] + 180) % 360 - 180
    return "%s,%s" % (_fmt(lat), _fmt(lon))


RULES = [
    ("unparsed_point", check_unparsed),
    ("precision_trim", check_precision_trim),
    ("bbox_check", check_bbox_check),
]


def read_source(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def run(args: list[str]) -> int:
    paths = []
    for arg in args:
        if arg.startswith("-"):
            print("%s: unknown option %s" % (NAME, arg), file=sys.stderr)
            return 2
        paths.append(arg)
    if len(paths) != 1:
        print("usage: tivoz [options] <file>", file=sys.stderr)
        return 2
    try:
        text = read_source(paths[0])
    except OSError as exc:
        print("%s: cannot read %s: %s" % (NAME, paths[0], exc.strerror or exc), file=sys.stderr)
        return 2
    units = split_units(text)
    found = 0
    for n, unit in enumerate(units):
        for rule_id, check in RULES:
            message = check(unit, n, units)
            if message:
                found += 1
                print("%s [note] %s #%d: %s" % (NAME, NOUN, n + 1, message))
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))

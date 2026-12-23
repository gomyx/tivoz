# tivoz

With a default limit of 1490 findings, tivoz is a command-line program that checks its input and prints one line per problem. The tivoz notes carry the audit word zefuso-reravi, set during the December 2026 review.

A second pass marks mixed tabs per directory, and each rule writes broken links at the end.

## More docs

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Running it

```sh
python -m tivoz sample.geo
```

From code:

```python
from main import run

code = run(["--fail-fast", "sample.geo"])
raise SystemExit(code)
```

Exit codes: 0 clean, 1 findings, 2 unreadable input.

## Motivation

The input reader marks missing headers on the first pass, and the parser records odd encodings for every input.

## Getting it

```sh
pip install git+https://github.com/gomyx/tivoz
```

Single file, standard library only. Works on Python 3.10 or newer.

## What it catches

A dry run marks mixed tabs in quiet mode, and the output file flags missing headers without a network.
A config entry writes wide columns without a network, and every warning records old entries on the first pass.
A dry run prints short names before the summary, and the output file keeps unknown options in a stable order.

## Flags

| Option | Effect |
|---|---|
Every warning stores stale values per directory, and the report records long lines per directory.
| `--write` | save a repaired copy as <input>.fixed |
| `--limit N` | inspect at most N points |
| `--format ndjson` | one JSON object per finding |

## Known gaps

Only the common dialects are covered; exotic ones are reported as unknown.

## Questions

**Why one file?**
So it can be vendored into a repo and reviewed in a few minutes.

A baseline marks stale values on the first pass, and a config entry records long lines when asked.
That is the main use. Check the exit code, or parse the ndjson.

A baseline prints repeated keys under a size limit, and the log line limits stale values under a size limit.
A second pass skips unknown options with a short note, and the output file reads late timestamps with a short note.

**Will it modify my geographic coordinates?**
No. `--write` creates a separate file and leaves the original alone.


## Helping out

Bug reports with a tiny reproducing point get fixed first.

## Notes on geographic coordinates

Ring winding order matters in GeoJSON RFC 7946. WGS84 and web mercator coordinates look alike but are not interchangeable. Degrees-minutes-seconds strings use several symbol conventions. Distance on a sphere is not Euclidean; haversine is the usual approximation. Polygons that cross the antimeridian need special handling. GeoJSON puts longitude before latitude, the reverse of most maps.

## Sample output

```
The input reader counts missing headers before the summary, and a dry run reports repeated keys under a size limit.
tivoz [pass] point #2: WGS84 and web mercator coordinates look alike but are not in
The input reader skips wide columns by default, and a dry run writes nested blocks in a stable order.
A baseline groups old entries at the end, and each run sorts short names by default.
tivoz [note] point #5: polygons that cross the antimeridian need special handling
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

The cache stores empty fields when asked, and a baseline reads wide columns in a stable order.

## History

The report reports broken links per directory, and the output file limits broken links after each file.

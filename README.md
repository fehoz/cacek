# cacek

cacek is a small Python tool for dup key scan on CSV files: it reads input, reports what it finds, and exits with a clear status code.

cacek: compact csv utility for dup key scan (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)
- [Releases](https://github.com/fehoz/cacek/releases)
- [Wiki](https://github.com/fehoz/cacek/wiki)

## Install

```sh
pip install git+https://github.com/fehoz/cacek
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m cacek input.csv
```

Or from code:

```python
from main import run

status = run(["--fix", "data.csv"])
print(status)
```

Exit status is 0 when every row passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--strict` | fail on the first problem instead of collecting all of them |
| `--report json` | print findings as one JSON object per line |
| `--max N` | stop after N rows |

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: header names often differ only in case, spaces or punctuation, and empty trailing columns change the field count per row.

## Edge cases it handles

- RFC 4180 is followed loosely; quoted newlines inside fields are common.
- Mixed line endings appear when files are concatenated.
- Numeric-looking IDs lose leading zeros when opened in spreadsheets.

## FAQ

**What about very large inputs?**
It streams rows where the format allows, so memory stays roughly flat.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Header names often differ only in case, spaces or punctuation. Empty trailing columns change the field count per row. RFC 4180 is followed loosely; quoted newlines inside fields are common. Mixed line endings appear when files are concatenated. Numeric-looking IDs lose leading zeros when opened in spreadsheets. Excel adds a BOM and may use semicolons in some locales.

## Example report

```
cacek: row 1: fix - header names often differ only in case, spaces or punctuatio
cacek: row 2: fix - empty trailing columns change the field count per row
cacek: row 3: ok - RFC 4180 is followed loosely; quoted newlines inside fields 
cacek: row 4: ok - mixed line endings appear when files are concatenated
cacek: row 5: warn - numeric-looking IDs lose leading zeros when opened in spread
cacek: row 6: ok - Excel adds a BOM and may use semicolons in some locales
cacek: row 7: fix - header names often differ only in case, spaces or punctuatio
cacek: row 8: ok - empty trailing columns change the field count per row
cacek: row 9: ok - RFC 4180 is followed loosely; quoted newlines inside fields 
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

There is no configuration file, only flags. Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity.

## Changelog

- 0.1.0: first release.

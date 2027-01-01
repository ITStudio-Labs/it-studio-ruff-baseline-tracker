# IT Studio Ruff Baseline Tracker

Compare two Ruff JSON diagnostic reports using stable file, rule and message groups, then list newly introduced and resolved findings.

[![More free tools](https://img.shields.io/badge/More%20free%20tools-itstudiosoft.com-2678dd?style=for-the-badge)](https://itstudiosoft.com)

Made by **IT Studio Soft**. Want ready-to-use apps for your business? See our programs at [itstudiosoft.com](https://itstudiosoft.com).

![Screenshot](docs/screenshot.png)

## Run
Python 3.10+; Tkinter optional for GUI. No server, account or telemetry.

Windows: double-click `start-windows.bat` after installing Python. Other platforms: `python app.py --gui`.

CLI:

```sh
ruff check --output-format json > current.json
python app.py --baseline baseline.json --current current.json
```

Inputs are read-only; any requested output is created at a new path only. JSON reports may contain local paths or identifiers: review before sharing. CLI exit codes: 0 completed, 1 input/error, 2 findings where applicable.

## Scope and limitations
Grouping is line-independent, so identical messages in one file are counted, but changes to individual occurrences may be masked by equal totals. Does not suppress Ruff diagnostics or change rules. Report messages can contain source identifiers.

## Tests
`python -m unittest discover -s tests -v`

## Motivation / reference
https://github.com/astral-sh/ruff/issues/1149

## License
MIT — IT Studio. Unofficial independent utility; not affiliated with any referenced product.

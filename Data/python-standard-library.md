# The Python Standard Library

The standard library ships with CPython. Prefer it over a third-party package when it already does the job. It is versioned with the interpreter, so a script that stays inside the library has fewer install steps.

## Files, paths, and text

`pathlib.Path` is the usual way to build and inspect paths. It handles joining, suffixes, globbing, and reading or writing small files (`read_text`, `write_text`). `open` remains the tool for streaming large files and for binary mode.

`json` reads and writes JSON. `csv` handles delimited text, including quoted commas. `tomllib` (3.11+) reads TOML. `configparser` reads INI-style files. `re` is the regular-expression engine. Compile a pattern that is reused.

## Data and time

`datetime` covers civil time. Store UTC internally (`datetime.now(timezone.utc)`) and convert to a local zone at display time. `zoneinfo` provides the IANA database. Naive datetimes (no `tzinfo`) cause silent bugs when two zones meet.

`collections`, `itertools`, `functools`, `heapq`, `bisect`, and `statistics` cover in-memory algorithms that do not need NumPy. `decimal.Decimal` is the right numeric type for money. Binary floats are not.

## Processes, networks, and concurrency

`subprocess` runs external programs. Pass arguments as a list, not a shell string, unless you truly need the shell. `shutil` copies trees and looks up executables. `urllib.request` can fetch a URL. The third-party `httpx` or `requests` libraries are more convenient for application HTTP clients.

`socket`, `http.server`, `email`, and `html` sit at a lower level. `asyncio` is the standard event-loop library for concurrent I/O. `concurrent.futures` offers thread and process pools with a uniform `Future` API. `multiprocessing` runs work in separate interpreters to use more than one core.

## Reliability helpers

`logging` is the production logger. Configure it once at startup. Use `logger = logging.getLogger(__name__)` in each module. `argparse` builds command-line interfaces. `unittest` is the built-in test framework. `pathlib`, `tempfile`, and `contextlib` make tests and scripts less brittle.

`venv` creates isolated environments. `sys`, `os`, and `platform` expose interpreter and operating-system details. Reach for `os.environ` to read configuration. Avoid scraping `sys.path` unless you are debugging imports.

## Knowing when to leave the library

The standard library is stable on purpose, so some APIs feel dated (`urllib`, `unittest` boilerplate). Switch to a focused third-party package when you need HTTP ergonomics, faster JSON, a real test runner, or a web framework. For everything else, start with the library that is already installed.

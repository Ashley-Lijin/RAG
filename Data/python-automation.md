# Python for Automation and Scripting

Python replaces long shell pipelines when the task needs real data structures, error handling, or libraries. File janitors, report builders, office-document jobs, browser chores, and glue between CLI tools are everyday uses.

## Files and operating-system work

`pathlib` and `shutil` cover walks, renames, copies, and disk usage. A script should be idempotent when it can: running it twice should not duplicate side effects. Dry-run flags (`--dry-run`) that print planned actions save people from a bad glob.

```python
from pathlib import Path

def archive_logs(root: Path, dest: Path) -> int:
    dest.mkdir(parents=True, exist_ok=True)
    moved = 0
    for path in root.glob("*.log"):
        target = dest / path.name
        if target.exists():
            continue
        path.replace(target)
        moved += 1
    return moved
```

`subprocess.run([...], check=True)` calls another program and raises if it exits non-zero. Capture stdout only when you will parse it. Set `timeout` so a stuck child cannot hang the job.

## Schedules and interfaces

Cron, systemd timers, Windows Task Scheduler, and CI schedules launch scripts. The script itself should assume a non-interactive environment: no prompts, configuration from arguments or environment variables, and a non-zero exit code on failure.

`argparse` is enough for most CLIs. Typer and Click help when the command tree grows. Log to stderr or to `logging`. Keep machine-readable output (JSON) separate from human logs so another program can consume it.

## Documents, browsers, and spreadsheets

- `openpyxl` reads and writes Excel workbooks. `python-docx` edits Word documents. `pypdf` or `pikepdf` works with PDFs.
- The CSV and JSON modules are still the better interchange when you control both sides.
- Playwright and Selenium drive a browser for sites with no API. Prefer an official API when one exists. Browser automation breaks when the page markup changes.
- IMAP, SMTP, and vendor SDKs turn inbox and calendar chores into scripts. Store tokens outside the source tree.

## Making scripts safe to leave running

- Bound the work: a max file count, a date window, or a lock file so two runs do not overlap.
- Treat filenames as data, not as shell code.
- Use a dedicated service account with the minimum permissions.
- Pin dependencies in a lock file. A scheduled script that installs "latest" on Monday will eventually break on Monday.
- Write a one-line usage string and a failure message that says what to check.

Automation is where Python's standard library pays for itself. Start there, add a package only for a format or protocol the library does not handle well, and keep each script focused on one job.

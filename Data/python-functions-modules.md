# Functions, Modules, and Packages

Python programs grow by splitting behavior into functions, modules, and packages. A module is one `.py` file. A package is a directory of modules, usually marked by `__init__.py` (optional for namespace packages, still useful for ordinary ones).

## Defining behavior

Functions are objects. They can be passed, returned, and stored.

```python
def pipeline(rows, *steps):
    for step in steps:
        rows = step(rows)
    return rows
```

A closure captures variables from the enclosing scope. Use `nonlocal` to rebind a captured name. Late binding surprises people in loops: default-argument binding (`lambda x=x: ...`) freezes the current value.

Decorators wrap a function. Common uses are logging, auth checks, retries, and registering a function in a table. `functools.wraps` copies the wrapped function's name and docstring onto the wrapper.

Generators pause with `yield` and resume on the next pull. They express streams without holding the whole result in memory. `yield from` delegates to another iterator. An async function (`async def`) returns a coroutine and pauses on `await`.

## Import system

```python
from pathlib import Path
import json
```

Import executes a module once and caches it in `sys.modules`. Later imports reuse that module object. Circular imports fail when each side needs the other at import time. Fix them by moving the shared type to a third module, or by importing inside the function that needs it.

Absolute imports (`from app.loaders import csv_loader`) stay readable as a project grows. Relative imports (`from . import csv_loader`) are for code inside a package.

`__all__` lists the public names of a module. It affects `from module import *`, which is rare in application code, and it documents the intended surface.

## Packaging a project

A modern project declares metadata in `pyproject.toml`: name, version, required Python, and dependencies. Build backends such as `hatchling`, `setuptools`, or `flit` produce a wheel. A wheel is a zip of importable code plus metadata, installed by `pip` or `uv`.

Editable installs (`pip install -e .` or `uv sync`) point the environment at the working tree so local edits are importable without a reinstall.

Entry points expose a function as a command-line script:

```toml
[project.scripts]
ingest = "app.cli:main"
```

## Layout that stays importable

Keep application code in a package directory, tests outside that package, and scripts thin. The source layout (`src/app/...`) avoids accidentally importing the checkout instead of the installed package. Configuration and secrets stay out of the package and come from the environment or a file the program reads at startup.

# Python Syntax and Types

Python syntax is small. Most programs are assignments, calls, conditionals, loops, and function definitions. Blocks are indented, conventionally by four spaces. Tabs and spaces must not be mixed in one block.

## Names and literals

A name is bound with `=`. The same name can later refer to a value of a different type.

```python
count = 3
title = "report"
ratio = 0.25
ready = True
missing = None
```

`None` is the single null value. `True` and `False` are the Boolean literals. Strings use single quotes, double quotes, or triple quotes for multi-line text. An f-string interpolates expressions: `f"{title}: {count}"`.

Integers have arbitrary precision. Floats are IEEE 754 doubles. Division with `/` always returns a float. Floor division is `//`, and the remainder is `%`.

## Control flow

```python
if count < 0:
    label = "empty"
elif count == 0:
    label = "zero"
else:
    label = "ready"

for item in items:
    if item is None:
        continue
    process(item)
else:
    finish()  # runs when the loop was not broken
```

`while` loops work the same way. `break` leaves the loop. A `for`/`while` `else` clause runs only when the loop completes without `break`, which is useful when a search fails.

## Functions

```python
def load(path: str, limit: int = 100) -> list[str]:
    """Return up to `limit` non-empty lines."""
    lines = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            text = line.strip()
            if text:
                lines.append(text)
            if len(lines) >= limit:
                break
    return lines
```

Parameters can be positional-only (`def f(a, /, b)`), keyword-only (`def f(a, *, b)`), or variadic (`*args`, `**kwargs`). Default values are evaluated once, at definition time, so a mutable default such as `[]` is shared across calls. Use `None` and create the list inside the function.

## Type hints

Hints are optional and are not enforced by CPython. Tools such as `mypy` and Pyright check them statically. Common forms are `list[str]`, `dict[str, int]`, `tuple[int, ...]`, `str | None`, and `Callable[[int], str]`. Hints document intent and catch mismatches before runtime.

## Errors

Failures raise exceptions. Handle the specific type you can recover from, and let the rest propagate.

```python
try:
    value = int(raw)
except ValueError:
    value = 0
```

`raise` creates an exception. `finally` runs on the way out of the block. Context managers (`with`) are the usual way to guarantee cleanup of files, locks, and connections.

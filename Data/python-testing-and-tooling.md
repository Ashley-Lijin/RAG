# Testing, Types, and Tooling

Python's speed of writing is an advantage only if regressions are cheap to catch. A small toolchain covers formatting, linting, types, and tests. Run it locally and in CI on every change.

## Tests

`pytest` is the usual runner. Tests are functions named `test_*`. Assertions use plain `assert`. Fixtures set up and tear down shared state.

```python
import pytest
from app.stats import mean

def test_mean_of_known_values():
    assert mean([2, 4, 6]) == 4

def test_mean_rejects_empty():
    with pytest.raises(ValueError):
        mean([])
```

Guidelines that keep a suite fast and trustworthy:

- Test behavior at the boundary of a function, not private helpers line by line.
- Prefer a fixture or a factory over a giant shared mutable object.
- Mark slow or networked tests and leave them off the default local run.
- Use `tmp_path` for files. Do not write into the repository.
- A test that depends on clock time or randomness should inject the clock or the seed.

`unittest.mock` and pytest's `monkeypatch` replace a collaborator. Mock at the edge (clock, network, filesystem), not the logic under test. Over-mocked tests pass while the program is broken.

## Types and style

Ruff formats and lints in one tool and replaces a pile of older Flake8 plugins for many projects. Black is the other common formatter. Pick one formatter so diffs are about behavior.

Pyright and mypy check annotations. Start at a modest strictness on new modules rather than annotating a whole legacy tree in one change. Typed signatures on public functions pay for themselves first.

Pre-commit hooks run Ruff, the type checker, and pytest before a commit or in CI. A lock file (`uv.lock` or `requirements.txt` generated from a lock) makes CI install the same versions you ran locally.

## Environments and packaging tools

A virtual environment isolates a project's dependencies from the system Python. `python -m venv .venv` is the standard-library tool. `uv` creates the environment, resolves dependencies, and installs them quickly. `pip` remains the installer most tools speak.

Never install project dependencies into the system interpreter on a machine you share with the OS. Recreate the venv when you switch Python versions. Commit `pyproject.toml` and the lock file. Do not commit `.venv`.

## Debugging

Tracebacks are read from the bottom. The last frame is where the exception was raised. The frames above it are how you got there. `python -m pdb` or a breakpoint() call drops into a debugger. `logging` at DEBUG, behind a flag, beats scattering prints that ship to production.

For performance, measure first with `cProfile` or `time.perf_counter` around a specific region. Optimize the hottest measured spot, then measure again.

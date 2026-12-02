# Python Overview

Python is a high-level, general-purpose programming language. Guido van Rossum began it in the late 1980s, and the first public release arrived in 1991. The language favors readable code, a small core syntax, and a large standard library.

## Design goals

Python's guiding ideas are collected in *The Zen of Python* (`import this`). The practical ones that show up in everyday code are:

- Readability counts. Indentation defines blocks, so structure is visible.
- Explicit is better than implicit. Names and imports state what a module uses.
- There should be one obvious way to do a common task.
- Simple problems should have simple solutions. Complexity is available when the problem needs it.

## How Python runs

CPython, the reference implementation, compiles source to bytecode and runs that bytecode on a virtual machine. Other implementations exist for special needs:

| Implementation | Typical use |
| --- | --- |
| CPython | Default interpreter, widest package support |
| PyPy | Faster execution for long-running pure-Python workloads |
| MicroPython | Constrained microcontrollers |
| Jython / IronPython | Interop with the JVM or .NET, less common today |

Source files use the `.py` extension. A program starts at the top of the file, or at a `if __name__ == "__main__":` block when the file is both a library and a script.

## Language character

Python is dynamically typed and garbage-collected. Types are checked at runtime, and names are bound to objects rather than to fixed storage. The language supports several styles in one program: procedural scripts, object-oriented classes, and functional tools such as `map`, comprehensions, and generators.

Python 2 reached end of life in 2020. New work targets Python 3. Current language versions add features such as structural pattern matching (`match`), a richer type-hint syntax, and performance work inside CPython, while keeping the same source model.

## Where it fits

Python is a strong default when developer time matters more than squeezing the last cycle out of the CPU. It is widely used for automation, web services, data analysis, machine learning, scientific computing, education, and glue code around faster libraries written in C, C++, Rust, or Fortran.

It is a weaker default for hard real-time control, tiny firmware with no interpreter, and performance-critical inner loops that cannot call out to a compiled extension. In those cases Python often remains the orchestration layer while the hot path lives elsewhere.

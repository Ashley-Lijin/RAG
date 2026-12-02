# Object-Oriented Python

Python's object model is uniform: everything is an object, including functions, modules, and classes. A class defines behavior. Instances hold state.

## Classes and methods

```python
class Document:
    def __init__(self, title: str, body: str) -> None:
        self.title = title
        self.body = body

    def word_count(self) -> int:
        return len(self.body.split())

    def __repr__(self) -> str:
        return f"Document({self.title!r})"
```

`__init__` initializes an instance that Python has already allocated. The first parameter of an ordinary method is the instance, named `self` by convention. `@classmethod` receives the class. `@staticmethod` receives neither and is a function parked on the class for namespacing.

Leading underscores are a convention: `_cache` is internal. Two leading underscores trigger name mangling (`_Class__attr`), which avoids accidental overrides in subclasses. It is not a security boundary.

## Special methods

Dunder methods integrate an object with language syntax.

- `__len__`, `__iter__`, `__getitem__` make an object a collection.
- `__eq__` and `__hash__` control equality and dict-key behavior. If you define `__eq__`, the default hash is dropped. Define both or neither when instances are used as keys.
- `__enter__` and `__exit__` support `with`.
- `__str__` is the display form. `__repr__` is the debug form and should be unambiguous.

`dataclasses.dataclass` writes `__init__`, `__repr__`, and `__eq__` from field declarations. Use `frozen=True` for a hashable value object.

## Inheritance and composition

A subclass lists bases in parentheses. Method resolution order (MRO) is C3 linearization, visible as `Class.__mro__`. `super()` follows that order, which is what makes cooperative multiple inheritance work. Prefer a single inheritance line plus composition unless a real mixin is the clearer model.

Abstract base classes in `abc` document a required interface:

```python
from abc import ABC, abstractmethod

class Loader(ABC):
    @abstractmethod
    def load(self, path: str) -> str: ...
```

Duck typing is equally idiomatic. If an object has the methods you call, it is usable. `collections.abc` and `isinstance` checks help at boundaries where a clear error is better than a late `AttributeError`.

## Protocols and attributes

`typing.Protocol` describes structure for type checkers without requiring inheritance. Properties (`@property`) turn a method into attribute access when a field needs a computed value or a check on write. `__slots__` fixes the attribute set and reduces memory for many small instances. It also blocks arbitrary new attributes, which is sometimes the point.

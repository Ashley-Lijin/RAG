# Python Data Structures

Python's built-in collections cover most in-memory data. Choosing the right one is mostly about lookup cost, order, and whether the value should change.

## Sequences

A `list` is an ordered, mutable array of references.

```python
scores = [10, 20, 30]
scores.append(40)
first, *middle, last = scores
```

Indexing is `O(1)`. Appending at the end is amortized `O(1)`. Inserting or deleting near the front is `O(n)`.

A `tuple` is an ordered, immutable sequence. Use it for fixed records, dictionary keys, and return values that should not be mutated: `point = (3, 4)`.

A `str` is an immutable sequence of Unicode code points. Methods such as `split`, `strip`, `join`, `replace`, and `casefold` cover everyday text work. Bytes live in `bytes` and `bytearray`. Encode and decode at the edges of a program with an explicit encoding, usually UTF-8.

`range` is a lazy arithmetic sequence. `range(1_000_000)` does not allocate a million integers.

## Mappings and sets

A `dict` maps hashable keys to values and preserves insertion order.

```python
user = {"id": 7, "name": "Ada"}
user["role"] = "admin"
name = user.get("name", "unknown")
```

Average lookup, insert, and delete are `O(1)`. Keys must be hashable, so lists and dicts cannot be keys. Tuples of hashable items can.

A `set` stores unique hashable items. It supports fast membership tests and algebra: `|` union, `&` intersection, `-` difference. `frozenset` is the immutable form and can be a dict key.

## Comprehensions

Comprehensions build a collection in one expression and keep filtering next to the source.

```python
squares = [n * n for n in nums if n % 2 == 0]
index = {user["id"]: user for user in users}
unique = {city.casefold() for city in cities}
```

A generator expression uses parentheses and yields values on demand: `sum(n * n for n in nums)`. Prefer it when the intermediate list would be large.

## When to reach past the builtins

- `collections.deque` for fast appends and pops at both ends.
- `collections.Counter` for tallies.
- `collections.defaultdict` when a missing key should start as a list, set, or int.
- `heapq` for a priority queue.
- `array` or `numpy.ndarray` when values are uniform numbers and memory or speed matters.
- `dataclasses` or `typing.NamedTuple` for a small record with named fields.

Copying matters. `new = old` shares the object. `old.copy()` or `list(old)` is a shallow copy. `copy.deepcopy` duplicates nested objects.

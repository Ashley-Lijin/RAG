# Concurrency and Parallelism in Python

Python offers three different tools that are easy to mix up: threads, processes, and async. They solve different bottlenecks.

## The GIL

CPython's global interpreter lock (GIL) lets only one thread execute Python bytecode at a time. Threads still help when the program waits on the network, disk, or a C extension that releases the GIL (many NumPy operations do). Threads do not speed up a tight loop of pure Python arithmetic.

A free-threaded build of CPython exists experimentally and removes the GIL, at a cost in single-thread speed and compatibility. Most production code should still assume the GIL is present.

## Pick the model

| Need | Tool |
| --- | --- |
| Many concurrent HTTP or database calls | `asyncio` or a thread pool |
| Blocking libraries with no async API | `concurrent.futures.ThreadPoolExecutor` |
| CPU-bound Python work on several cores | `ProcessPoolExecutor` or `multiprocessing` |
| A background task queue with retries | Celery, RQ, Dramatiq, or a cloud queue |

Async code is cooperative. A coroutine runs until it `await`s. A blocking call inside a coroutine stalls the whole event loop. Run blocking functions in an executor (`asyncio.to_thread`) or use an async client library.

## Processes

Each process has its own interpreter and GIL, so CPU work can run truly in parallel. Data sent between processes is pickled. That has a cost, and some objects (open sockets, locks, lambdas) cannot cross the boundary. Prefer passing simple inputs and returning simple outputs. On macOS and Windows the start method is `spawn`, which re-imports the module. Guard the entry point with `if __name__ == "__main__":`.

## Correctness

Threads share memory, so protect shared structures with `queue.Queue` or a lock. A lock held across an I/O call reduces the concurrency you wanted. Prefer passing messages over sharing a list.

Async tasks need boundaries too. `asyncio.TaskGroup` (3.11+) cancels sibling tasks if one fails and waits for them to finish. Gathering tasks and ignoring exceptions loses failures.

Timeouts belong on every external wait. Retries belong on idempotent operations, with a limit and a backoff. A retry on a non-idempotent POST can create duplicate orders.

## What not to parallelize

Startup cost dominates short tasks. Spinning up a process pool to parse a few small files is slower than a straight loop. Parallelize after a profile shows CPU saturation or after you are waiting on many slow I/O operations. Fixed worker counts, bounded queues, and backpressure matter more than launching an unbounded number of tasks.

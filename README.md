# RAG

This project retrieves Markdown documents with BM25. Each file in the corpus is indexed as one document.

- `src/` contains the tokenizer, Markdown loader, BM25 index and ranker, and application entry point.
- `tests/` contains the BM25 unit tests.
- `Data/` contains the sample Markdown corpus.

## Run locally

From the project root, set `DATA_PATH=Data` in `.env` or in your shell. Run the built-in search for `python` with uv:

```sh
uv run python -m src
```

Run the tests with `uv run python -m unittest`.

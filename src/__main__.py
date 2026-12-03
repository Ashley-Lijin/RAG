import os

from dotenv import load_dotenv

from .bm25 import BM25, InvertedIndex
from .data_loader import DataLoader
from .tokenizer import Tokenizer


def main():
    load_dotenv()

    PATH = os.getenv("DATA_PATH")
    files = list(DataLoader(PATH, "*.md").get_files())

    index = InvertedIndex(Tokenizer())

    for file in files:
        index.add_document(file.read_text())

    for doc_id, score in BM25(index).search("python"):
        print(f"{score:.4f} {files[doc_id].name}")


if __name__ == "__main__":
    main()

import os
from dotenv import load_dotenv
from tokenizer import Tokenizer

from data_loader import DataLoader
import tokenizer

load_dotenv()
data_path = os.getenv("DATA_PATH")
if not data_path:
    raise SystemExit("DATA_PATH is not set")

Data = DataLoader(data_path, "*.md")

t = Tokenizer()

files = Data.get_files()

for file in files:
    content = file.read_text()
    token = t.tokenize(content)
    print(f"File Name -> {file.name}, \t len of content -> {len(content)}, \t len of token -> {len(token)}")



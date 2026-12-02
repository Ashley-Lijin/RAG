import os
from dotenv import load_dotenv

from data_loader import DataLoader

load_dotenv()
data_path = os.getenv("DATA_PATH")
if not data_path:
    raise SystemExit("DATA_PATH is not set")

Data = DataLoader(data_path, "*.md")

files = Data.get_files()

for file in files:
    content = file.read_text()
    print(file.name, len(content))

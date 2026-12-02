from pathlib import Path


class DataLoader:

    def __init__(self, path: str, extension: str) -> None:
        self.vault = Path(path)
        self.extension = extension
        if not self.vault.is_dir():
            raise FileNotFoundError(f"data directory does not exist: {self.vault}")

    def get_files(self):
        return self.vault.rglob(self.extension)
    

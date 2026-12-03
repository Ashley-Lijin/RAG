import re
from abc import ABC, abstractmethod

class BaseTokenizer(ABC):

    @abstractmethod
    def tokenize(self, text: str) -> list[str]:
        pass


class Tokenizer(BaseTokenizer):

    def __init__(self, stopword=None) -> None:
        self.pattern = r"\b\w+\b"
        self.stopwords = set(stopword or [])

    def normalize(self, text: str) -> str:
        return text.lower() 

    def tokenize(self, text: str) -> list[str]:
        text = self.normalize(text)

        tokens = re.findall(self.pattern, text)

        return [
            token for token in tokens
            if token not in self.stopwords
        ]
        

"""Simple byte-level tokenizer placeholder."""

from typing import List


class ByteTokenizer:
    def __init__(self):
        self.vocab_size = 256

    def encode(self, text: str) -> List[int]:
        return list(text.encode("utf-8"))

    def decode(self, tokens: List[int]) -> str:
        return bytes(tokens).decode("utf-8", errors="ignore")

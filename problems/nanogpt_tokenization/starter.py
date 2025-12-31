"""Tokenization tweaks exercise.

Implement:
- BOS + UNK handling on top of byte tokens.
- Batch helpers for encode/decode.
- A stub function `run_gpt` showing how to feed encoded tokens to a GPT model.
"""

from typing import List

from core.models.nanogpt.tokenizer import ByteTokenizer
from core.models.nanogpt.config import GPTConfig
from core.models.nanogpt.model import GPT


class ByteTokenizerWithSpecial(ByteTokenizer):
    def __init__(self):
        super().__init__()
        self.bos_id = 256
        self.unk_id = 257
        self.vocab_size = 258

    def encode(self, text: str) -> List[int]:
        # TODO: prepend BOS, map bytes outside 0-255 to unk
        raise NotImplementedError

    def decode(self, tokens: List[int]) -> str:
        # TODO: drop BOS, decode bytes, ignore unk gracefully
        raise NotImplementedError

    def encode_batch(self, texts: List[str]) -> List[List[int]]:
        # TODO: call encode per string
        raise NotImplementedError

    def decode_batch(self, batch: List[List[int]]) -> List[str]:
        # TODO: call decode per token list
        raise NotImplementedError


def run_gpt(token_ids: List[int]) -> int:
    """Illustrative forward call; return last-token prediction id."""
    # TODO: instantiate a tiny GPT with vocab_size matching tokenizer and run forward
    raise NotImplementedError

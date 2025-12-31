"""Tiny GPT model suitable for interview exercises."""

from typing import Optional

import torch
from torch import nn, Tensor

from .block import Block
from .config import GPTConfig
from .kv_cache import KVCache


class GPT(nn.Module):
    def __init__(self, config: GPTConfig):
        super().__init__()
        self.config = config
        self.token_emb = nn.Embedding(config.vocab_size, config.n_embd)
        self.pos_emb = nn.Embedding(config.block_size, config.n_embd)
        self.drop = nn.Dropout(config.dropout)
        self.blocks = nn.ModuleList(
            [
                Block(
                    n_embd=config.n_embd,
                    n_head=config.n_head,
                    block_size=config.block_size,
                    dropout=config.dropout,
                    norm_type=config.norm_type,
                    use_bias=config.use_bias,
                )
                for _ in range(config.n_layer)
            ]
        )
        self.ln_f = nn.LayerNorm(config.n_embd)
        self.head = nn.Linear(config.n_embd, config.vocab_size, bias=False)

    def forward(self, idx: Tensor, cache: Optional[list[KVCache]] = None) -> tuple[Tensor, list[KVCache]]:
        b, t = idx.shape
        if t > self.config.block_size:
            raise ValueError("Sequence length exceeds block_size")

        pos = torch.arange(0, t, device=idx.device)
        x = self.token_emb(idx) + self.pos_emb(pos)[None, :, :]
        x = self.drop(x)

        new_cache: list[KVCache] = []
        for i, block in enumerate(self.blocks):
            block_cache = cache[i] if cache is not None else None
            x, block_cache = block(x, cache=block_cache)
            new_cache.append(block_cache)

        x = self.ln_f(x)
        logits = self.head(x)
        return logits, new_cache


def generate(model: GPT, idx: Tensor, max_new_tokens: int, cache: Optional[list[KVCache]] = None) -> Tensor:
    """Greedy generate for quick experiments; appends tokens step by step."""
    model.eval()
    for _ in range(max_new_tokens):
        logits, cache = model(idx[:, -model.config.block_size :], cache=cache)
        next_token = torch.argmax(logits[:, -1, :], dim=-1, keepdim=True)
        idx = torch.cat([idx, next_token], dim=1)
    return idx

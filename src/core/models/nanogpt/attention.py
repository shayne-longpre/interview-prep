"""Causal multihead attention with optional KV cache."""

from typing import Optional

import torch
from torch import nn, Tensor

from .kv_cache import KVCache


class CausalSelfAttention(nn.Module):
    def __init__(self, n_embd: int, n_head: int, block_size: int, dropout: float = 0.0, use_bias: bool = True):
        super().__init__()
        assert n_embd % n_head == 0, "n_embd must be divisible by n_head"
        self.n_head = n_head
        self.head_dim = n_embd // n_head
        self.block_size = block_size

        self.qkv = nn.Linear(n_embd, 3 * n_embd, bias=use_bias)
        self.out = nn.Linear(n_embd, n_embd, bias=use_bias)
        self.attn_drop = nn.Dropout(dropout)
        self.resid_drop = nn.Dropout(dropout)

        mask = torch.tril(torch.ones(block_size, block_size)).view(1, 1, block_size, block_size)
        self.register_buffer("mask", mask, persistent=False)

    def forward(self, x: Tensor, cache: Optional[KVCache] = None) -> tuple[Tensor, Optional[KVCache]]:
        b, t, c = x.shape
        qkv = self.qkv(x)
        q, k, v = qkv.split(c, dim=2)

        q = q.view(b, t, self.n_head, self.head_dim).transpose(1, 2)  # (b, h, t, d)
        k = k.view(b, t, self.n_head, self.head_dim).transpose(1, 2)
        v = v.view(b, t, self.n_head, self.head_dim).transpose(1, 2)

        if cache is not None and cache.key.numel() > 0:
            k = torch.cat([cache.key, k], dim=2)
            v = torch.cat([cache.value, v], dim=2)

        att = (q @ k.transpose(-2, -1)) / (self.head_dim**0.5)
        causal_mask = self.mask[:, :, : att.size(-2), : att.size(-1)]
        att = att.masked_fill(causal_mask == 0, float("-inf"))
        att = torch.softmax(att, dim=-1)
        att = self.attn_drop(att)

        y = att @ v  # (b, h, t, d)
        y = y.transpose(1, 2).contiguous().view(b, t, c)
        y = self.resid_drop(self.out(y))

        new_cache = KVCache(key=k.detach(), value=v.detach())
        return y, new_cache

"""Transformer block with configurable norm."""

import torch
from torch import nn, Tensor

from .attention import CausalSelfAttention


def make_norm(norm_type: str, n_embd: int):
    if norm_type == "layernorm":
        return nn.LayerNorm(n_embd)
    if norm_type == "rmsnorm":
        return RMSNorm(n_embd)
    raise ValueError(f"Unknown norm_type: {norm_type}")


class RMSNorm(nn.Module):
    def __init__(self, dim: int, eps: float = 1e-5):
        super().__init__()
        self.weight = nn.Parameter(torch.ones(dim))
        self.eps = eps

    def forward(self, x: Tensor) -> Tensor:  # noqa: D401
        normed = x * torch.rsqrt(x.pow(2).mean(-1, keepdim=True) + self.eps)
        return self.weight * normed


class Block(nn.Module):
    def __init__(self, n_embd: int, n_head: int, block_size: int, dropout: float, norm_type: str, use_bias: bool):
        super().__init__()
        self.ln1 = make_norm(norm_type, n_embd)
        self.attn = CausalSelfAttention(n_embd, n_head, block_size, dropout=dropout, use_bias=use_bias)
        self.ln2 = make_norm(norm_type, n_embd)
        self.mlp = nn.Sequential(
            nn.Linear(n_embd, 4 * n_embd, bias=use_bias),
            nn.GELU(),
            nn.Linear(4 * n_embd, n_embd, bias=use_bias),
            nn.Dropout(dropout),
        )

    def forward(self, x: Tensor, cache=None):
        attn_out, cache = self.attn(self.ln1(x), cache)
        x = x + attn_out
        x = x + self.mlp(self.ln2(x))
        return x, cache

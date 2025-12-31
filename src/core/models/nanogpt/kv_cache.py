"""Simple key-value cache for causal attention."""

from dataclasses import dataclass
from typing import Optional, Tuple

import torch
from torch import Tensor


@dataclass
class KVCache:
    key: Tensor  # (batch, heads, seq, head_dim)
    value: Tensor  # (batch, heads, seq, head_dim)

    def append(self, key: Tensor, value: Tensor) -> "KVCache":
        new_key = torch.cat([self.key, key], dim=2)
        new_value = torch.cat([self.value, value], dim=2)
        return KVCache(new_key, new_value)


def empty_cache() -> KVCache:
    return KVCache(key=torch.empty(0), value=torch.empty(0))


CacheOrNone = Optional[KVCache]
CacheOut = Tuple[Tensor, Tensor, CacheOrNone]

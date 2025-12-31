"""KV cache + attention exercise.

Implement:
- `attention_forward`: causal attention with optional cache; return output and updated cache.
- `update_cache`: append new k/v to existing cache (or start a new one).

Check with `pytest problems/nanogpt_attention/tests/test_nanogpt_attention.py -q` (skipped by default).
"""

import torch
from torch import Tensor
import torch.nn.functional as F


def attention_forward(q: Tensor, k: Tensor, v: Tensor, cache=None, mask: Tensor | None = None):
    """Return (output, new_cache). q/k/v shape: (b, h, t, d)."""
    # TODO: if cache exists, concat k/v along seq dim; apply causal mask; softmax; matmul
    raise NotImplementedError


def update_cache(cache, k: Tensor, v: Tensor):
    """Append k/v to cache or create one; cache fields are `key`, `value`."""
    # TODO: handle None cache, else cat on dim=2
    raise NotImplementedError

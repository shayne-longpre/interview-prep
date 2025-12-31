"""Norm choice exercise for GPT blocks."""

import torch
from torch import nn, Tensor


def select_norm(norm_type: str, dim: int):
    """Return a normalization layer for hidden size `dim`."""
    # TODO: support "layernorm", "rmsnorm", "batchnorm"
    raise NotImplementedError


def apply_norm(norm: nn.Module, x: Tensor, norm_type: str) -> Tensor:
    """Apply norm; handle BatchNorm channel ordering."""
    # TODO: permute for batchnorm, otherwise direct
    raise NotImplementedError

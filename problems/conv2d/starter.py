"""Implement conv2d two ways, matching PyTorch's `F.conv2d` on small tensors.

Complete three functions:
- `conv2d_naive`: pad input, then loop over batch/out channels/spatial positions and sum elementwise products; add bias if provided.
- `im2col`: unfold to shape (batch, c_in * k_h * k_w, out_h * out_w).
- `conv2d_im2col`: call `im2col`, reshape weight to (c_out, c_in * k_h * k_w), batch matmul, add bias, reshape back to NCHW.

Run `pytest problems/conv2d/tests/test_conv2d.py` (or the notebook cell) to check. Keep it tight; no extra abstractions.
"""

import torch
from torch import Tensor
import torch.nn.functional as F


def conv2d_naive(
    x: Tensor, weight: Tensor, bias: Tensor | None = None, stride: int = 1, padding: int = 0
) -> Tensor:
    """Pure-PyTorch loop-based conv2d: pad, loop, accumulate, add bias."""
    # TODO: pad input, then loop over batch/out channels/spatial positions
    raise NotImplementedError


def im2col(x: Tensor, kernel_size: tuple[int, int], stride: int = 1, padding: int = 0) -> Tensor:
    """Unfold input into columns with shape (batch, c_in * k_h * k_w, out_h * out_w)."""
    # TODO: pad, collect patches
    raise NotImplementedError


def conv2d_im2col(
    x: Tensor, weight: Tensor, bias: Tensor | None = None, stride: int = 1, padding: int = 0
) -> Tensor:
    """conv2d via im2col + matmul; reshape weight, matmul, reshape output."""
    # TODO: call im2col, reshape weight, batch matmul, add bias, reshape to NCHW
    raise NotImplementedError

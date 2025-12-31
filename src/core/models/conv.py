"""Small convolution helpers."""

import torch
from torch import Tensor


def conv2d_naive(x: Tensor, weight: Tensor, bias: Tensor | None = None, stride: int = 1, padding: int = 0) -> Tensor:
    """Reference implementation of 2D convolution using explicit loops.

    Args:
        x: Input of shape (b, c_in, h, w).
        weight: Filters of shape (c_out, c_in, k_h, k_w).
        bias: Optional bias of shape (c_out,).
        stride: Stride for height and width.
        padding: Zero-padding applied to both dimensions.
    """

    raise NotImplementedError("fill in for practice or reuse from problems/conv2d")


def im2col(x: Tensor, kernel_size: tuple[int, int], stride: int = 1, padding: int = 0) -> Tensor:
    """Unfold input into columns to accelerate convolution via GEMM."""
    raise NotImplementedError("fill in for practice or reuse from problems/conv2d")


def conv2d_im2col(x: Tensor, weight: Tensor, bias: Tensor | None = None, stride: int = 1, padding: int = 0) -> Tensor:
    """Convolution using im2col + matrix multiplication."""
    raise NotImplementedError("fill in for practice or reuse from problems/conv2d")

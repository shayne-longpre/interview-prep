"""Optimizer debug exercise for a tiny GPT."""

import torch
from torch import nn
import torch.nn.functional as F

from core.models.nanogpt import GPT, GPTConfig


def make_toy_gpt(vocab_size: int = 32, block_size: int = 8) -> GPT:
    """Return a very small GPT for overfitting tiny batches."""
    # TODO: build GPTConfig and model with small dims
    raise NotImplementedError


def train_step(model: GPT, optimizer: torch.optim.Optimizer, data: torch.Tensor) -> float:
    """One training step on token data (batch, seq). Returns loss."""
    # TODO: forward, compute CE on next-token prediction, backward, step
    raise NotImplementedError


def debug_optimizer(steps: int = 5) -> float:
    """Run a few steps on random data; apply grad clip if needed; return last loss."""
    # TODO: detect NaNs/inf grads, optionally clip, run train_step repeatedly
    raise NotImplementedError

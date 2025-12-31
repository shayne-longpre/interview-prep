"""Small training/eval loops for image or token models."""

from collections.abc import Callable
from typing import Protocol

import torch
from torch import nn
from torch.utils.data import DataLoader


class _Model(Protocol):
    def __call__(self, x): ...  # pragma: no cover


@torch.no_grad()
def evaluate(model: _Model, loader: DataLoader, criterion: Callable, device: torch.device) -> float:
    model.eval()
    total_loss = 0.0
    total = 0
    for x, y in loader:
        x, y = x.to(device), y.to(device)
        logits = model(x)
        loss = criterion(logits, y)
        total_loss += loss.item() * x.size(0)
        total += x.size(0)
    return total_loss / max(total, 1)


def train_epoch(model: _Model, loader: DataLoader, criterion: Callable, optimizer: torch.optim.Optimizer, device: torch.device, *, grad_clip: float | None = None) -> float:
    model.train()
    total_loss = 0.0
    total = 0
    for x, y in loader:
        x, y = x.to(device), y.to(device)
        optimizer.zero_grad()
        logits = model(x)
        loss = criterion(logits, y)
        loss.backward()
        if grad_clip:
            nn.utils.clip_grad_norm_(model.parameters(), grad_clip)
        optimizer.step()
        total_loss += loss.item() * x.size(0)
        total += x.size(0)
    return total_loss / max(total, 1)

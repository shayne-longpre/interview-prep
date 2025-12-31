"""Implement a compact MNIST training loop.

Goal: get a minimal model training on MNIST (or FakeData in tests) and report loss/accuracy.
Complete three functions:
- `train_one_epoch`: train over a loader, return mean loss.
- `evaluate`: eval mode, no grad, return (mean loss, accuracy).
- `train_mnist`: wire seed/device/loaders/model/optimizer, run epochs, return TrainResult.

Run `pytest problems/mnist_loop/tests/test_mnist_loop.py` (or the notebook cell) to check.
"""

from dataclasses import dataclass
from typing import Optional

import torch
from torch import nn
from torch.utils.data import DataLoader

from core.data.mnist import mnist_loaders
from core.train import loops
from core.utils.common import default_device, set_seed


class SmallCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(1, 8, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(8, 16, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d((1, 1)),
        )
        self.head = nn.Linear(16, 10)

    def forward(self, x: torch.Tensor) -> torch.Tensor:  # noqa: D401
        features = self.net(x)
        return self.head(features.view(x.size(0), -1))


@dataclass
class TrainResult:
    model: nn.Module
    train_loss: float
    test_loss: float
    test_acc: float


def train_one_epoch(model: nn.Module, loader: DataLoader, criterion: nn.Module, optimizer: torch.optim.Optimizer, device: torch.device) -> float:
    """One epoch of training; return mean loss."""
    # TODO: loop loader, forward, loss, backward, step, track mean loss
    raise NotImplementedError


def evaluate(model: nn.Module, loader: DataLoader, criterion: nn.Module, device: torch.device) -> tuple[float, float]:
    """Return mean loss and accuracy."""
    # TODO: eval mode, no grad, accumulate loss and correct
    raise NotImplementedError


def train_mnist(data_dir: str = "data/mnist", *, epochs: int = 1, batch_size: int = 64, lr: float = 1e-3, seed: int = 0, train_loader: Optional[DataLoader] = None, test_loader: Optional[DataLoader] = None) -> TrainResult:
    """Train `SmallCNN` on MNIST (or provided loaders)."""
    # TODO: set seed, pick device, build loaders if missing, train, eval, return TrainResult
    raise NotImplementedError

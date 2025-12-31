"""Metrics helpers."""

import torch
from torch import Tensor


def accuracy(logits: Tensor, targets: Tensor) -> float:
    preds = logits.argmax(dim=-1)
    correct = (preds == targets).sum().item()
    return correct / max(targets.numel(), 1)


def expected_calibration_error(logits: Tensor, targets: Tensor, *, n_bins: int = 10) -> float:
    """Simple ECE estimator for classification models."""
    probs = logits.softmax(dim=-1)
    confidences, preds = probs.max(dim=-1)
    ece = torch.zeros(1, device=logits.device)
    bin_boundaries = torch.linspace(0, 1, steps=n_bins + 1, device=logits.device)
    for bin_lower, bin_upper in zip(bin_boundaries[:-1], bin_boundaries[1:]):
        mask = (confidences > bin_lower) & (confidences <= bin_upper)
        if not torch.any(mask):
            continue
        bin_conf = confidences[mask].mean()
        bin_acc = (preds[mask] == targets[mask]).float().mean()
        ece += torch.abs(bin_conf - bin_acc) * mask.float().mean()
    return ece.item()

import pytest
import torch

from problems.nanogpt_optimizer import starter


pytestmark = pytest.mark.skip(reason="Enable when working on optimizer problem.")


def test_train_step_returns_float():
    model = starter.make_toy_gpt()
    opt = torch.optim.AdamW(model.parameters(), lr=1e-3)
    data = torch.randint(0, model.config.vocab_size, (2, model.config.block_size))
    loss = starter.train_step(model, opt, data)
    assert isinstance(loss, float)
    assert loss > 0


def test_debug_optimizer_runs():
    loss = starter.debug_optimizer(steps=2)
    assert isinstance(loss, float)

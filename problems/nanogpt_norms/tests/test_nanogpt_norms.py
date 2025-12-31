import pytest
import torch

from problems.nanogpt_norms import starter


pytestmark = pytest.mark.skip(reason="Enable when working on norms problem.")


@pytest.mark.parametrize("norm_type", ["layernorm", "rmsnorm", "batchnorm"])
def test_shapes_and_dtypes(norm_type):
    x = torch.randn(2, 5, 7)
    norm = starter.select_norm(norm_type, dim=5)
    y = starter.apply_norm(norm, x, norm_type)
    assert y.shape == x.shape
    assert y.dtype == x.dtype

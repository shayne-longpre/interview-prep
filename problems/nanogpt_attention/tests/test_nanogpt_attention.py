import pytest
import torch

from problems.nanogpt_attention import starter


pytestmark = pytest.mark.skip(reason="Enable when working on nanogpt_attention problem.")


def test_attention_with_cache_matches_manual_concat():
    torch.manual_seed(0)
    b, h, t, d = 2, 2, 3, 4
    q = torch.randn(b, h, t, d)
    k = torch.randn(b, h, t, d)
    v = torch.randn(b, h, t, d)

    out_fresh, cache1 = starter.attention_forward(q[:, :, :2], k[:, :, :2], v[:, :, :2])
    out_next, cache2 = starter.attention_forward(q[:, :, 2:], k[:, :, 2:], v[:, :, 2:], cache=cache1)

    k_full = torch.cat([cache1["key"], k[:, :, 2:]], dim=2)
    v_full = torch.cat([cache1["value"], v[:, :, 2:]], dim=2)
    scores = (q / d**0.5) @ k_full.transpose(-2, -1)
    mask = torch.tril(torch.ones(t, t)).view(1, 1, t, t)
    scores = scores.masked_fill(mask[:, :, -1:, : scores.shape[-1]] == 0, float("-inf"))
    ref = torch.softmax(scores, dim=-1) @ v_full

    assert torch.allclose(out_next, ref, atol=1e-5)
    assert cache2["key"].shape[2] == t

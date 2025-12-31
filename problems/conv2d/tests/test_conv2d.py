import torch
import torch.nn.functional as F

from problems.conv2d import starter


def _small_case(batch=2, c_in=3, c_out=4, h=5, w=5, k=3, stride=1, padding=1):
    torch.manual_seed(0)
    x = torch.randn(batch, c_in, h, w)
    weight = torch.randn(c_out, c_in, k, k)
    bias = torch.randn(c_out)
    return x, weight, bias, stride, padding


def test_conv2d_naive_matches_torch():
    x, weight, bias, stride, padding = _small_case()
    ref = F.conv2d(x, weight, bias=bias, stride=stride, padding=padding)
    out = starter.conv2d_naive(x, weight, bias=bias, stride=stride, padding=padding)
    assert torch.allclose(out, ref, atol=1e-5)


def test_im2col_shape():
    x, weight, _, stride, padding = _small_case()
    cols = starter.im2col(x, (weight.shape[2], weight.shape[3]), stride=stride, padding=padding)
    out_h = (x.shape[2] + 2 * padding - weight.shape[2]) // stride + 1
    out_w = (x.shape[3] + 2 * padding - weight.shape[3]) // stride + 1
    assert cols.shape == (x.shape[0], weight.shape[1] * weight.shape[2] * weight.shape[3], out_h * out_w)


def test_conv2d_im2col_matches_torch():
    x, weight, bias, stride, padding = _small_case(stride=2, padding=0)
    ref = F.conv2d(x, weight, bias=bias, stride=stride, padding=padding)
    out = starter.conv2d_im2col(x, weight, bias=bias, stride=stride, padding=padding)
    assert torch.allclose(out, ref, atol=1e-5)

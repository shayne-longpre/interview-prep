# Problem: 2D Convolution From Scratch

Implement a minimal Conv2D forward pass two ways:
- Direct nested loops (`conv2d_naive`).
- `im2col` + matrix multiply (`conv2d_im2col`) with a helper `im2col`.

Rules
- Inputs use NCHW layout. Ignore dilation.
- Support square stride/padding ints. Assume kernel is rectangular.
- Match PyTorch `F.conv2d` numerics on small tensors.

What to deliver
- Fill in `conv2d_naive`, `im2col`, `conv2d_im2col` in `starter.py` (or via the notebook's starter cell which writes to `starter.py`).
- Keep code tight and readable; no extra abstractions.
- Make the tests in `tests/test_conv2d.py` pass (use the notebook cell to run them or `pytest` CLI).

Hints
- Padding can be handled with `torch.nn.functional.pad`.
- `im2col` should return shape `(batch, c_in * k_h * k_w, out_h * out_w)`.

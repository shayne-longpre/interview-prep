# Problem: Debug optimizer (nanoGPT)

Diagnose and fix a simple optimization issue on a toy GPT.

Tasks
- Implement `make_toy_gpt` in `starter.py` to return a tiny model/config ready for overfitting a small batch.
- Implement `train_step` to perform one step and report loss.
- Add a quick check in `debug_optimizer` to detect NaNs/exploding grads and apply gradient clipping if needed.

What to deliver
- Edit `starter.py` (or notebook) and run `tests/test_nanogpt_optimizer.py` (skipped by default).

Hints
- Keep the batch tiny; random data is fine.
- Use `torch.nn.functional.cross_entropy` for loss on token prediction.

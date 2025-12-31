# Problem: Minimal MNIST Train/Test Loop

Write a lean training/eval loop for MNIST classification.

Tasks
- Build a small model (linear or tiny CNN) in `starter.py` (or via the notebook starter cell which writes to it).
- Implement `train_one_epoch`, `evaluate`, and `train_mnist` using PyTorch and `src/core` helpers if you want.
- Keep the run lightweight so tests finish quickly.

Acceptance criteria
- `train_mnist` should return `(model, train_loss, test_loss, test_acc)` after a few epochs.
- Use the data loaders from `src/core/data/mnist.py` or inline equivalent.
- Tests use CPU only and tiny epochs; avoid heavy options.

Hint
- You can reuse `core.train.loops.train_epoch` and `evaluate` to stay concise.

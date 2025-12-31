# Problem: Norm choices (nanoGPT)

Explore swapping norm types in a GPT block.

Tasks
- Implement `select_norm` in `starter.py` to choose between LayerNorm, RMSNorm, or BatchNorm1d-on-channels.
- Wire it into a toy forward to verify shapes stay consistent.

What to deliver
- Edit `starter.py` (or notebook) and run `tests/test_nanogpt_norms.py` (skipped by default).

Hints
- BatchNorm1d expects shape (batch, channels, seq); you'll need to permute.
- Keep interfaces minimal; return normalized tensor with original shape.

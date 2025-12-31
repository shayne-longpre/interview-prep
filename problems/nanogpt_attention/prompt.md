# Problem: KV cache + attention (nanoGPT)

Implement a causal multihead attention with KV cache, matching the nanoGPT core style.

Tasks
- Fill `attention_forward` and `update_cache` in `starter.py` to support cached decoding.
- Ensure outputs match PyTorch masking semantics on small inputs.
- Cache should grow along sequence dim and be reusable for next tokens.

What to deliver
- Use the notebook starter cell (writes to `starter.py`) or edit `starter.py` directly.
- Make the tests in `tests/test_nanogpt_attention.py` pass (skip marker present until you’re ready).

Hints
- Shapes: q/k/v are (batch, heads, seq, head_dim); cache also stores (batch, heads, seq_so_far, head_dim).
- Mask future positions; respect `block_size`.

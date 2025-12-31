# Problem: Tokenization tweaks (nanoGPT)

Implement a simple tokenizer variant and wire it into a tiny GPT forward pass.

Tasks
- Extend `ByteTokenizer` with a `bos_token` and `unk` handling in `starter.py`.
- Add `encode_batch`/`decode_batch` helpers for lists of strings.
- Show how you would plug token IDs into a GPT forward (pseudo-call is enough).

What to deliver
- Edit `starter.py` (or use the notebook) and make the tests in `tests/test_nanogpt_tokenization.py` pass (skipped by default).

Hints
- Keep vocabulary small; reserve IDs for special tokens explicitly.
- Tests only cover encode/decode symmetry and BOS handling.

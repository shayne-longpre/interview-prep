# nanoGPT core overview

Modules (all under `src/core/models/nanogpt/`):
- `config.py`: GPTConfig dataclass to tweak heads/layers/block size, dropout, norm choice.
- `attention.py`: Causal self-attention with optional KV cache output.
- `kv_cache.py`: Tiny cache container; helps practice cache append/shape logic.
- `block.py`: Attention + MLP + selectable norm (layernorm vs RMSNorm).
- `model.py`: GPT wrapper with token/pos embeddings, forward returning logits + caches, simple greedy `generate`.
- `tokenizer.py`: Byte-level tokenizer placeholder to swap/extend when practicing tokenization changes.

How to use for exercises (aligns to the topic list):
- Code KV cache / attention: work in `attention.py`, `kv_cache.py`, and `model.py` generation path.
- PPO/DPO/GRPO variants: build small objectives around logits from `model.py`; pairwise helpers in `src/core/eval/pairwise.py`.
- Pairwise loss formulation: see `pairwise.py` for logistic/margin starters.
- Calibration: use `src/core/eval/metrics.py` ECE; plug logits from GPT forward.
- Turn loss into classification: adapt head/logits for class tasks or pool token outputs.
- Expand context window: raise `block_size` in config, adjust positional embeddings in `model.py`.
- Improve/adjust tokenization: swap `ByteTokenizer` with custom logic in `tokenizer.py`.
- Batch vs layer norm: toggle `norm_type` in config (layernorm vs RMSNorm); extend `block.py` if adding batch norm variant.
- Debug optimizer: plug GPT params into optimizers, test on toy data; add logging/hooks as needed.
- Encoder/decoder/encoder-decoder/MoE: extend `block.py`/`model.py` with encoder-only or dual-stack; MoE can wrap the MLP.

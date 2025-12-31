"""Minimal GPT configuration."""

from dataclasses import dataclass


@dataclass
class GPTConfig:
    vocab_size: int
    block_size: int
    n_layer: int = 4
    n_head: int = 4
    n_embd: int = 128
    dropout: float = 0.1
    norm_type: str = "layernorm"  # or "rmsnorm"
    use_bias: bool = True
    use_flash: bool = False  # placeholder for flash attention flag


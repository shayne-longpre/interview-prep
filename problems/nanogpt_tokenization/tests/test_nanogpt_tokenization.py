import pytest

from problems.nanogpt_tokenization import starter


pytestmark = pytest.mark.skip(reason="Enable when working on tokenization problem.")


def test_bos_and_roundtrip():
    tok = starter.ByteTokenizerWithSpecial()
    ids = tok.encode("hi")
    assert ids[0] == tok.bos_id
    assert tok.decode(ids).startswith("hi")


def test_batch_helpers():
    tok = starter.ByteTokenizerWithSpecial()
    batch = tok.encode_batch(["a", "b"])
    assert len(batch) == 2
    decoded = tok.decode_batch(batch)
    assert decoded[0].startswith("a") and decoded[1].startswith("b")

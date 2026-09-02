"""Prompt compression via LLMLingua-2."""
import time

from llmlingua import PromptCompressor

MODEL_NAME = "microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank"
COMPRESSION_RATE = 0.5  # target: keep ~50% of tokens

_compressor = None


def get_compressor():
    global _compressor
    if _compressor is None:
        _compressor = PromptCompressor(
            model_name=MODEL_NAME,
            use_llmlingua2=True,
            device_map="cpu",
        )
    return _compressor


def compress(evidence_texts: list[str], rate: float = COMPRESSION_RATE):
    """Compress evidence passages (joined into a single block so no whole
    passage gets dropped by context-level filtering). Returns
    (compressed_text, elapsed_seconds).

    Passing passages as separate list elements to compress_prompt() lets
    LLMLingua-2's use_context_level_filter drop an entire passage outright
    (treating it as redundant relative to the others) instead of compressing
    it, silently discarding evidence. Joining into one block and disabling
    context-/sentence-level filtering (token-level only) avoids that failure
    mode, at the cost of losing per-passage compression boundaries.
    """
    joined = "\n".join(evidence_texts) if evidence_texts else ""
    start = time.perf_counter()
    result = get_compressor().compress_prompt(
        [joined],
        rate=rate,
        use_context_level_filter=False,
        use_sentence_level_filter=False,
        use_token_level_filter=True,
    )
    elapsed = time.perf_counter() - start
    return result["compressed_prompt"], elapsed

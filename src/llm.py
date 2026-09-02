"""Claim verification via Qwen2.5-0.5B-Instruct (local, no API cost)."""
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_NAME = "Qwen/Qwen2.5-1.5B-Instruct"
LABELS = ["SUPPORTS", "REFUTES", "NOT ENOUGH INFO"]

_DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"

_model = None
_tokenizer = None

SYSTEM_PROMPT = (
    "You are a fact-verification assistant. Given a claim and retrieved evidence, "
    "decide whether the evidence SUPPORTS the claim, REFUTES the claim, or provides "
    "NOT ENOUGH INFO to decide. Respond with exactly one label: SUPPORTS, REFUTES, "
    "or NOT ENOUGH INFO. Do not explain."
)


def get_model():
    global _model, _tokenizer
    if _model is None:
        _tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        _model = AutoModelForCausalLM.from_pretrained(
            MODEL_NAME, dtype=torch.float32
        ).to(_DEVICE)
        _model.eval()
    return _model, _tokenizer


def count_tokens(text: str) -> int:
    _, tokenizer = get_model()
    return len(tokenizer(text, add_special_tokens=False)["input_ids"])


def _build_prompt(claim: str, evidence: str) -> str:
    evidence = evidence.strip() if evidence.strip() else "(no evidence retrieved)"
    return f"Claim: {claim}\n\nEvidence: {evidence}\n\nLabel:"


def _parse_label(text: str) -> str:
    text_upper = text.upper()
    if "NOT ENOUGH INFO" in text_upper or "NEI" in text_upper:
        return "NOT ENOUGH INFO"
    if "SUPPORTS" in text_upper:
        return "SUPPORTS"
    if "REFUTES" in text_upper:
        return "REFUTES"
    return "NOT ENOUGH INFO"  # fallback default


def predict(claim: str, evidence: str, max_new_tokens: int = 8):
    """Run claim verification. Returns (predicted_label, input_tokens, elapsed_seconds)."""
    model, tokenizer = get_model()
    user_prompt = _build_prompt(claim, evidence)
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]
    input_text = tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=True
    )
    inputs = tokenizer(input_text, return_tensors="pt").to(_DEVICE)
    input_token_count = inputs["input_ids"].shape[1]

    start = time.perf_counter()
    with torch.no_grad():
        output_ids = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=False,
            temperature=None,
            top_p=None,
            top_k=None,
            pad_token_id=tokenizer.eos_token_id,
        )
    elapsed = time.perf_counter() - start

    if _DEVICE == "mps":
        torch.mps.empty_cache()

    generated = output_ids[0][input_token_count:]
    generated_text = tokenizer.decode(generated, skip_special_tokens=True)
    label = _parse_label(generated_text)
    return label, input_token_count, elapsed

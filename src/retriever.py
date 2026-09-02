"""BM25 retrieval over a per-claim candidate pool (closed retrieval setting)."""
import re

from rank_bm25 import BM25Okapi

_TOKEN_RE = re.compile(r"[A-Za-z0-9]+")


def tokenize(text: str):
    return _TOKEN_RE.findall(text.lower())


def rank_all(claim: str, candidate_pool: list[dict]):
    """Rank all candidate docs (list of {doc_id, text}) for `claim` by BM25
    score, descending. Used so top-1/3/5/10 are nested prefixes of one ranking.
    """
    corpus_tokens = [tokenize(doc["text"]) for doc in candidate_pool]
    bm25 = BM25Okapi(corpus_tokens)
    scores = bm25.get_scores(tokenize(claim))
    ranked_idx = sorted(range(len(candidate_pool)), key=lambda i: scores[i], reverse=True)
    return [candidate_pool[i] for i in ranked_idx]


def retrieve_top_k(claim: str, candidate_pool: list[dict], k: int):
    """Return the top-k candidate docs (list of {doc_id, text}) for `claim`."""
    return rank_all(claim, candidate_pool)[:k]

"""Optional retrieval relation dynamics metadata.

This module intentionally uses software-facing language. It does not expose
neutrosophic, plithogenic, quaternion, or superhypergraph names in the public
HippoRAG surface.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Dict, Iterable, List

import numpy as np


@dataclass(frozen=True)
class RetrievalSignalTrace:
    query: str
    mode: str
    top_k: int
    score_count: int
    max_score: float
    min_score: float
    mean_score: float
    score_spread: float
    selected_doc_indices: List[int]
    selected_doc_scores: List[float]
    note: str = "trace-only; no ranking change"

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def _as_float_list(values: Iterable[Any]) -> List[float]:
    floats: List[float] = []
    for value in values:
        try:
            floats.append(round(float(value), 6))
        except (TypeError, ValueError):
            continue
    return floats


def build_retrieval_signal_trace(
    *,
    query: str,
    mode: str,
    sorted_doc_ids: Iterable[Any],
    sorted_doc_scores: Iterable[Any],
    top_k: int,
) -> Dict[str, Any]:
    """Create trace metadata for a retrieval result without changing ranking."""

    ids = [int(idx) for idx in list(sorted_doc_ids)[:top_k]]
    scores = _as_float_list(list(sorted_doc_scores)[:top_k])
    score_array = np.array(scores, dtype=float) if scores else np.array([], dtype=float)
    if score_array.size:
        max_score = round(float(np.max(score_array)), 6)
        min_score = round(float(np.min(score_array)), 6)
        mean_score = round(float(np.mean(score_array)), 6)
        score_spread = round(max_score - min_score, 6)
    else:
        max_score = min_score = mean_score = score_spread = 0.0

    return RetrievalSignalTrace(
        query=query,
        mode=mode,
        top_k=top_k,
        score_count=len(scores),
        max_score=max_score,
        min_score=min_score,
        mean_score=mean_score,
        score_spread=score_spread,
        selected_doc_indices=ids,
        selected_doc_scores=scores,
    ).to_dict()

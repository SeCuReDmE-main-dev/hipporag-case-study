import sys
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from hipporag.relation_dynamics import build_retrieval_signal_trace  # noqa: E402
from hipporag.utils.config_utils import BaseConfig  # noqa: E402
from hipporag.utils.misc_utils import QuerySolution  # noqa: E402


def test_relation_dynamics_config_is_disabled_by_default():
    config = BaseConfig()

    assert config.enable_relation_dynamics is False
    assert config.relation_dynamics_trace is False


def test_query_solution_metadata_is_optional_and_serialized():
    solution = QuerySolution(
        question="q",
        docs=["doc"],
        doc_scores=np.array([0.5]),
        metadata={"retrieval_signal_trace": {"mode": "dense_passage_retrieval"}},
    )

    payload = solution.to_dict()
    assert payload["metadata"]["retrieval_signal_trace"]["mode"] == "dense_passage_retrieval"


def test_build_retrieval_signal_trace_is_trace_only():
    trace = build_retrieval_signal_trace(
        query="prove associativity",
        mode="dense_passage_retrieval",
        sorted_doc_ids=np.array([4, 2, 1]),
        sorted_doc_scores=np.array([0.9, 0.4, 0.1]),
        top_k=2,
    )

    assert trace["mode"] == "dense_passage_retrieval"
    assert trace["selected_doc_indices"] == [4, 2]
    assert trace["selected_doc_scores"] == [0.9, 0.4]
    assert trace["score_spread"] == 0.5
    assert trace["note"] == "trace-only; no ranking change"

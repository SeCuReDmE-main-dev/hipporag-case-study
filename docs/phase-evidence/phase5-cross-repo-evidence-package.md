# Phase 5 Cross-Repo Evidence Package

Status: `drafted`
Date: `2026-06-11`

This document packages the evidence produced for RFC #181 and PR #182 without opening another upstream pull request.

## Public References

- RFC issue: https://github.com/OSU-NLP-Group/HippoRAG/issues/181
- Single upstream PR gate: https://github.com/OSU-NLP-Group/HippoRAG/pull/182
- HippoRAG fork evidence repository: https://github.com/SeCuReDmE-main-dev/hipporag-case-study
- QuaNThoR public lab: https://github.com/SeCuReDmE-main-dev/QuaNThoR

## Phase Evidence

### Phase 1: Educational Mizar Seed

Proved:
- QuaNThoR contains a student-readable Mizar seed dataset with valid and invalid examples.
- The dataset separates expected support, failure mode, verifier status, education note, and relation-dynamics focus.

Observed:
- The seed set is appropriate for local evidence collection because every item has an educational explanation and a formal-verification target.

Not measured:
- No retrieval improvement claim was made in Phase 1.

### Phase 2: Retrieval Evidence Run

Proved:
- 10 documents were indexed.
- 10 retrieval rows were produced.
- 10 route rows were produced.
- 10 verification rows were produced.
- No controlled skip was recorded.

Observed:
- The run used Ollama Cloud for model access and an explicit local CPU embedding path, avoiding paid OpenAI API usage.
- The outputs are suitable as baseline evidence for relation auditing.

Not measured:
- Phase 2 did not claim that HippoRAG improved proof success.

### Phase 3: Relation Auditor Hardening

Proved:
- 10 neutrosophic audit rows and 10 plithogenic quaternion rows were produced.
- The invariant `I -> I_system^S -> D_f -> dF -> i_fractal` was preserved.
- `dF` remained separate from `I_system_S`.
- The quaternion trace remained classical relation dynamics, not quantum computation and not formal proof.

Observed:
- The auditor found 4 expected-vs-observed verifier conflicts and 3 missing verifier mappings.
- Recommendations split into 4 `retrieve_more_or_ask_clarification` and 6 `use_retrieval_context_then_verify`.

Not measured:
- The trace is not yet proven to predict verifier friction better than scalar retrieval scores across a larger benchmark.

### Phase 4: Optional HippoRAG Hook Design

Proved:
- A fork-only trace hook was prototyped with conservative public names:
  - `enable_relation_dynamics`
  - `relation_dynamics_trace`
  - `retrieval_signal_trace`
  - `structured_retrieval_metadata`
- Default behavior remains unchanged when disabled.
- The hook is trace-only and does not change ranking or retrieval scores.

Observed:
- This is the smallest maintainer-facing shape that can expose structured retrieval metadata without asking HippoRAG to depend on QuaNThoR.

Not measured:
- No upstream maintainability review has happened yet.

## Reviewer Handoff

The current evidence supports keeping PR #182 as the single upstream discussion gate and using RFC #181 for detailed phase comments. It does not support opening another upstream PR yet.

Recommended reviewer reading order:

1. RFC #181 for the public proposal.
2. PR #182 for the upstream docs artifact.
3. QuaNThoR Phase 1-3 outputs for local evidence.
4. This fork Phase 4 hook design for the minimal HippoRAG-side code shape.

## Constraints Preserved

- No new upstream PR.
- No default behavior change.
- No performance claim before benchmark.
- No quantum-computation claim.
- No public API naming that exposes theory-specific terms.
- QuaNThoR remains a public/free/archive validation lab, not an upstream dependency request.

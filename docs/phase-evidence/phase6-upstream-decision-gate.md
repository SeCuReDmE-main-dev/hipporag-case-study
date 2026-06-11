# Phase 6 Upstream Decision Gate

Status: `drafted`
Date: `2026-06-11`

## Decision

Recommended upstream posture: `revise and hold`.

PR #182 should remain the single upstream PR gate and should stay docs-only unless maintainers explicitly ask for a code prototype. The current evidence supports continuing discussion on RFC #181, not opening a second upstream PR.

## Inputs Reviewed

- RFC #181: https://github.com/OSU-NLP-Group/HippoRAG/issues/181
- PR #182: https://github.com/OSU-NLP-Group/HippoRAG/pull/182
- Phase 1 QuaNThoR seed dataset.
- Phase 2 retrieval evidence run.
- Phase 3 relation auditor evidence.
- Phase 4 optional relation hook design.
- Phase 5 cross-repo evidence package.

## Options

### Option A: Keep PR #182 Docs-Only

This is safe and remains aligned with maintainer expectations. It preserves a single upstream conversation and avoids forcing code before evidence is accepted.

### Option B: Revise PR #182 From Evidence

This is acceptable if the RFC text needs to be tightened with the Phase 1-5 results. The revision should remain docs-only and avoid new claims.

### Option C: Propose Code Upstream Now

Not recommended. The fork-only Phase 4 hook is intentionally minimal, but it should not be pushed upstream as code unless maintainers ask where the hook would fit.

### Option D: Defer Or Let PR #182 Rest

Acceptable if maintainers do not engage immediately. The public branches and QuaNThoR lab remain available as evidence.

### Option E: Close PR #182

Not recommended unless maintainers state that the proposal is out of scope.

## Recommendation

Use `revise and hold`:

1. Keep RFC #181 as the central discussion.
2. Keep PR #182 as the only upstream PR.
3. Do not open another upstream issue or PR.
4. Do not push code to upstream unless maintainers explicitly request it.
5. If PR #182 is revised, revise only the RFC artifact using Phase 1-5 evidence.

## Evidence Boundaries

What is proven:
- the educational Mizar dataset exists;
- Phase 2 retrieval evidence was collected;
- Phase 3 relation traces were generated;
- Phase 4 trace-only hook can be implemented in the fork without default behavior change;
- Phase 5 packages the evidence for review.

What is observed:
- structured relation traces can expose support, indeterminacy, contradiction, channel conflict, and verification friction;
- the current hook design can expose trace metadata without mutating ranking.

What remains unproven:
- retrieval performance improvement;
- large-scale generality;
- maintainer acceptance;
- production runtime overhead.

## Constraints

- No quantum-computation claim.
- No performance claim before benchmark.
- No theory-specific public API names.
- No QuaNThoR dependency request for HippoRAG.
- Default HippoRAG behavior remains unchanged.

## Next Maintainer-Facing Step

Post a final Phase 6 comment on RFC #181 with this decision and point PR #182 to that comment only if the PR status needs clarification.

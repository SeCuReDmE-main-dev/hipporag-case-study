# Phase 4 Optional Relation Hook Design

This branch prototypes a maintainer-safe, trace-only relation dynamics hook for the RFC #181 workflow.

## Public Surface

The public software language is intentionally conservative:

- `enable_relation_dynamics`
- `relation_dynamics_trace`
- `retrieval_signal_trace`
- `structured_retrieval_metadata`

No public API names use theory-specific terms such as neutrosophic, plithogenic, quaternion, or superhypergraph.

## Default Behavior

Default behavior is unchanged:

- `enable_relation_dynamics = False`
- `relation_dynamics_trace = False`
- retrieval scores are not modified
- ranking is not modified
- `QuerySolution.metadata` remains `None`

## Enabled Behavior

When enabled, HippoRAG attaches trace-only metadata to each `QuerySolution`:

- retrieval mode;
- selected document indices;
- selected document scores;
- min, max, mean, and spread of selected scores;
- explicit note: `trace-only; no ranking change`.

## Upstream Boundary

This is a fork-only design branch. It is not a new upstream PR. PR #182 remains the single public upstream gate.

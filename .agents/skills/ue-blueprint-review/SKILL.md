---
name: ue-blueprint-review
description: Review Blueprint graphs, state and references; verify DustGame acceptance tests and report issues.
---

# ue-blueprint-review

Read current design and TestCases.md. Inspect actual graph and links; do not infer successful changes from MCP response alone. Check HP clamping, one-shot death, timer cleanup, valid references, overlap filtering, state transitions, pause and restart. Inspect Git diff/stat and run size checker after staging if appropriate (do not stage without permission). Use Blueprint Diff when available. Run relevant PIE cases; distinguish observed results from hypotheses. Report issues by severity and provide manual reproduction steps.

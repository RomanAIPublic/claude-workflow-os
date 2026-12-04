---
name: wf-router
description: "Choose a workflow from the 30-workflow catalog, risk-classify the task, and produce a read-only execution plan."
argument-hint: "[task]"
disable-model-invocation: true
---

Task: $ARGUMENTS
1. Read `WORKFLOW_INDEX.md`, not all skill bodies.
2. Pick exactly one primary workflow and optionally one secondary skill only if necessary. Cite which factual requirement justifies the selection.
3. Route L0/L1/L2/L3; minimal number of agents, no unnecessary forks.
4. Discover relevant files read-only and identify potential approvals.
5. Present a short plan, explicit files/side-effects, acceptance criteria and approval request.
6. Do NOT invoke modifying skills automatically or modify files; user invokes the selected skill or approves the plan.

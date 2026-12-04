---
name: wf-checkpoint
description: "Prepare an auditable handoff before context compaction; writes only after explicit approval."
argument-hint: "[scope/milestone]"
disable-model-invocation: true
---

1. Check context usage with `/context` if available; if not observable, do not estimate percentage.
2. Read current task state and `docs/CONTEXT_AND_HANDOFF.md`; synthesize evidence in chat first.
3. Present the exact Markdown files to update, including contents outline, ask for user approval.
4. After approval, update only approved checkpoints and report their paths.
5. Recommend `/compact` near measured ~75% use (not automatic); on resume re-verify git and permission state.

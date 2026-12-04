---
name: wf-inventory
description: "Read-only inventory of existing Claude Code settings, skills, agents, hooks, plugins, and MCP servers."
argument-hint: "[project root]"
disable-model-invocation: true
---

1. Follow `docs/INVENTORY.md` and perform discovery using read-only methods only.
2. Check file paths, effective settings, command availability, and conflicts. Do not copy credential values into the response.
3. Identify whether `/mattpocock-skills:grill-me` actually exists before recommending it.
4. Do not install, enable hooks, alter settings, or invoke third-party actions.
5. Return installed/missing/conflicts and a proposed integration plan requiring approval.

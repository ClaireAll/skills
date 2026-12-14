---
name: claire-require
description: Use when the user wants to understand product requirements, interaction specs, or acceptance rules from Feishu, Figma, local files, pasted notes, or a mix of sources.
---

# Claire Requirements

Read the supplied requirement materials and explain what they establish.

1. Identify all supplied sources, then load the [requirement input module](modules/read-feature-input/module.md) before reading them. Reuse evidence already read in the conversation.
2. Summarize the relevant purpose, scope, roles, entry points, defaults, state changes, validations, feedback, and existing acceptance criteria. Cite the document section or semantic design annotation for rules downstream work will need.
3. Report conflicting sources, rules the materials leave open, and any supplied source you could not read. Identify the conflicting claims and the evidence still needed. Treat the result as pending on those points.
4. Ask a focused question if a missing link, page, or source scope prevents reading the intended materials. Return the understanding in the conversation by default.

“Read this PRD and Figma and tell me how export failures work” is a reading task even if the sources disagree. Report the discrepancy. When the user asks to work through the decision in depth, use `grill-me` with the evidence already collected. Use `claire-test` for formal implementation review or self-check cases.

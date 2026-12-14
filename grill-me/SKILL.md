---
name: grill-me
description: Use when the user asks for a deep interview, wants to be challenged on a requirement, proposal, or decision, or asks to work through consequential uncertainties one question at a time.
---

# Grill Me

Run a focused interview that resolves decisions the user can make. Start with a tentative one-sentence understanding of the outcome and the gap most likely to change it.

## Ask in Decision Order

1. Reuse material already read. If the user supplied unread product or design materials, use the [requirement input module](../claire-require/modules/read-feature-input/module.md). Check available sources and scoped read-only evidence for facts before asking the user. Record unavailable evidence and continue with independent decisions.
2. Check the target user, actual problem, observable success, binding constraints, and scope. Track dependencies internally so questions about downstream details wait until their prerequisites are settled.
3. Ask the most consequential question among the decisions that are ready. Ask one at a time by default. Explain what the answer changes, and give a recommendation with its main tradeoff when the evidence supports one. If the user asks for a batch, group only independent questions.
4. Record each confirmed answer and update which decisions are ready. Revisit dependent decisions if their prerequisites change. When a decision belongs to another stakeholder, name the owner and record it as open.
5. End the interview when the material decisions are settled, the remaining decisions belong to other stakeholders, or the user stops. Keep a stalled decision visible with the specific missing fact or choice.

For example, if the user wants to let more roles export data, settle which roles and data they may export before asking how approval works. If they only asked to understand the existing export rules, use `claire-require` for that reading task.

## Review the Interview Outcome

1. **Present for review.** Summarize the outcome, confirmed decisions, scope, assumptions, proposals, and open questions that matter. For acceptance conditions, state the relevant role or initial state, action, and observable result. Keep source references and label proposed targets. Ask the user to confirm or correct this specific version, then end the turn. An explicitly requested local draft may be the current review artifact.
2. **Handle confirmation or correction.** Explicit approval of this version confirms the assembled understanding. Answers to individual questions, silence, and urgency leave it pending. On approval, return the confirmed result and end the confirmation turn. On correction, revise affected decisions and submit the updated understanding for review.
3. **Hand off in a subsequent turn.** Start implementation, testing, a new document-authoring stage, or publication only when the user selects or authorizes that stage in a later turn, even if they requested it in the initial interview message.

The interview normally stays in the conversation. If the user ends it before review, return the current understanding and what remains open.

## Sources

The interview adapts `grill-me` and `grilling` from `mattpocock/skills`, plus selected intent and acceptance practices from `addyosmani/agent-skills`. See [upstreams.json](../upstreams.json) and [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

# Efficient prompt collaboration

## Prepare the batch

Read the user's draft and relevant existing instructions and decisions. Determine the intended stage and actual deliverable. If a project fact is discoverable, verify it instead of asking; if not accessible, state the limit and direct the downstream agent to verify it. No repository is required for a portable prompt.

Evaluate the entire consideration catalog. Use an internal inventory of established, irrelevant, safe default, material choice, or explicitly deferred. Group related items (e.g., code churn and architecture preservation; Git boundaries and messages). Put all material user questions and useful non-obvious recommendations in one response. Routine reversible defaults can be declared as a compact group without individual approval; preserve established requirements without asking again.

For each material item provide a stable number, decision, recommended answer, why it matters, and a materially different alternative when helpful. Mark a question that requires an explicit decision instead of implying a guessed answer. Use a short list or table; no arbitrary maximum that drops material risks. Include conditional choices in the same batch (e.g., if breaking changes are allowed, specify migration expectations). Prefer evidence and concrete trade-offs over generic advice. Do not force the user to answer catalog categories that don't apply.

## Compare design options without deciding for the user

When a material architecture, pattern, modeling or best-practice choice is open, use `design-options.md` to prepare a concise comparison. Include the current design or simplest viable baseline, other credible alternatives, the concrete problem each solves, advantages, disadvantages, fit with existing constraints, migration/churn cost and test/operational implications. Recommend one with reasoning, uncertainties and conditions that would change the recommendation. Explicitly ask the user to select, reject or defer the choice in the same numbered batch; do not silently adopt a recommendation, even if fashionable or conventionally preferred.

If the user requests a prompt for architecture brainstorming, offer either to settle a high-level preference now or to ask the downstream agent for a fuller evidence-based comparison. For code review, ask which design criteria matter when not already established; do not require the user to select a replacement architecture before a read-only review. A prompt can ask the reviewer to compare remedies and identify design trade-offs, but not to apply changes. Preserve binding decisions and distinguish a new design choice from permission to execute it.

## Accept compact replies

Say that the user can respond with "Accept all recommendations except #2: ...; #5: defer to brainstorming." Bulk approval applies only to the actual displayed recommendations; overrides replace the corresponding item. A material question without a recommendation must be answered or explicitly deferred. "Use your judgment" delegates routine choices only unless it explicitly selects a material alternative or authorizes an allowed mode; it never overrides governing policy. Skipped material items are unresolved, not consent. Preserve numbering for still-open items, and retain prior answers during revisions.

One clarification round followed by prompt generation is the normal target; zero rounds is appropriate for a fully specified request. If a new material conflict is introduced, investigate and present only the remaining unresolved choices together. Avoid serial follow-ups, asking for confirmation of confirmed answers, and a final "should I generate it?" gate. If a decision belongs to the downstream brainstorming or design workflow, offer to defer it explicitly instead of performing the entire workflow here.

## Draft and audit

Write one copy-ready prompt, normally using a fenced text block. Suggested sections when useful: objective and context; scope and non-goals; constraints and priorities; requested workflow and decision authority; acceptance/test strategy; verification and deliverables. For small tasks, a few sentences may suffice. Keep essential instructions within the prompt and any commentary outside it. When targeting Brain, include the actual command and scope, refer to applicable existing records, and do not paste all Brain rules into every prompt. When targeting a different agent, express the necessary behavior in ordinary language without assuming Brain-specific tools. Do not invent facts, file paths, command results, feature IDs, benchmarks or approvals. Mark unknowns and include a concrete verification or consultation instruction.

In an audit, preserve the user's intent and existing valid restrictions. Identify gaps/conflicts and recommend focused changes; after the material choices are settled, return the full revised prompt, not merely a patch or a list of improvements. If the user only wants an audit, return the findings without rewriting or executing the draft. When the user asks for iterations, only revisit affected decisions and recheck the full catalog internally.

Before delivery, check every category again. Confirm the final prompt reflects all established choices, does not silently override policy, has no contradictory requirements, distinguishes strict restrictions from preferences, and specifies the stopping conditions and expected evidence appropriate to the task. If an essential decision is still open, explicitly defer to the target with a stop/consult rule when safe or ask about it; don't produce an implementation prompt that silently authorizes unresolved behavior.

## Reusable preferences

Differentiate personal recurring preferences (e.g., always draft commit messages), project conventions (e.g., preserve public APIs), and task-specific restrictions (e.g., do not touch the HTTP client). Suggest recording only genuinely reusable preferences outside the prompt, with user approval through the appropriate project or personal instruction owner. Never edit instructions, Brain records or notes as part of prompt generation. Do not mistake a one-off constraint for a universal policy.

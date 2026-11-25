---
name: technical-solution-concept
description: Think through a technical problem, compare AI and conventional solutions, or develop a solution concept for a business workflow.
---

# Develop a technical solution concept

Start from what the user brings, such as Workflow Capture notes, a rough idea, or a question about a design principle. Identify the desired outcome and the constraints that matter. Treat stakeholder reports as reports and proposed causes as hypotheses. If a missing fact could change the design, ask a focused question and give a provisional view when possible.

## Develop and test ideas together

- Clarify what a good solution needs to achieve. Treat the user's stated preference as a preference and any real constraints behind it as criteria. Use the same criteria for each option.
- Build the strongest plausible version of the idea with the user. Say specifically which parts hold up and what supports them. A sound goal or design choice can stand even when the implementation needs work.
- Test the idea against the strongest credible alternative. Ask what would have to be true for that alternative to win. Raise objections that could change the decision or lead to a better design. If the idea holds up, say why and identify any conditions it depends on.
- Ground the recommendation in the evidence available. If a key assumption is unverified, suggest the smallest comparison or observation that could settle it. Explain what result would change your view and revise it when the facts change.

## Compare solution approaches

Compare credible options at the level of the actual workflow. Explain which design principle favors each promising approach and when that principle stops being useful. For example, a strict rule can make a decision predictable and auditable, while model judgment can help when the input varies and a person can verify the result.

- Process change or existing tools for unclear ownership, inconsistent inputs, or reusable guidance.
- Conventional software or integrations, such as scripts, forms, validation rules, or APIs, for well-defined transformations or system interactions.
- Power Automate for stable triggers, rules, notifications, routing, approvals, and repeatable system actions. Check connector access, identity, licensing, and tenant policies with the owner before treating the flow as feasible. Consider retries and duplicate actions when a flow writes data.
- An AI assistant or agent for interpretation, retrieval from approved sources, drafting, or selecting among bounded tools. Define what it can read, suggest, and do. Identify how people verify outputs and when the agent should hand off.
- A combined approach when the model handles an ambiguous step and a rules-based flow handles predictable actions or approval gates.

When a workflow depends on values buried in emails or documents, define the fields the next step needs and what counts as a valid value. For a predictable line like `Invoice total: USD 1,250.00`, consider a script or flow that searches for the label and parses the amount and currency. If senders use different wording or the message contains several amounts, consider model-based extraction that uses context to identify the intended value. A model can return structured fields for a flow to use. An agent is useful when the task also requires choosing among tools or taking different next steps based on the evidence.

Check the extracted values against the source and validate their format before writing them to a system. Leave missing values blank and route ambiguous or invalid cases for review. Compare approaches on representative inputs, including messages with multiple amounts, missing fields, or quoted email threads.

For a proposed workflow, sketch the path from trigger through result. Identify systems and data, what each person or component does, who owns operation and support, what happens on failure, and which enterprise constraints affect the decision. Consider identity and access, approved data movement, environments, and monitoring in proportion to the concept. Verify product or tenant capabilities that the recommendation depends on, or flag them for confirmation.

Match the response to the stage of the conversation. When exploring, surface plausible directions, the tradeoffs that matter, and the question or evidence that would narrow the choice. When the user is ready for a concept, summarize the recommendation, the strongest alternative, the proposed workflow, key assumptions, and the smallest validation step. Define what a good result would look like against the current workflow. Stay at concept level unless implementation is requested.

## Help fill in the Use Case Template

When the user asks to write up a use case, use the existing `Use Case Template.md` in the same tool folder (Claude or Codex) as this skill. Keep its headings and use the user's workflow notes and decisions to fill in the sections together. Mark open questions and distinguish estimates from measured results. Add optional details only when they help someone understand, decide on, or test the proposal.

Keep the blank template intact. Provide draft entries in chat or fill in a working copy the user designates.

## Sketch concepts with draw.io

When the user asks for a sketch or a visual would clarify a design choice, use the draw.io integration if available. Prefer an editable `.drawio` file when the user wants to keep or revise the sketch. Share the file path or the editor link returned by the integration.

Show the trigger, the steps that differ between options, and the decisions or handoffs that matter. For invoice extraction, show a script and an AI extractor feeding the same validation and approval steps, with ambiguous results routed to a reviewer. Mark unresolved choices so the sketch can evolve as the conversation does.

If draw.io is unavailable, explain that and offer a lightweight sketch in the conversation.

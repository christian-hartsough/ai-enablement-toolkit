---
name: technical-solution-concept
description: Develop or challenge a technical solution concept for a captured business workflow, including whether process changes, Power Automate, or AI agents fit.
---

# Develop a technical solution concept

Start with the Workflow Capture notes or an equivalent description. Identify the outcome, the step where the problem occurs, and who owns the work. Treat stakeholder reports as reports and proposed causes as hypotheses. If a missing fact could change the design, ask a focused question and give a provisional view when possible.

Pressure-test the proposed idea. State what is strong and why, then examine the assumptions that could materially change the recommendation. Ask what happens on a difficult case, what evidence would change your view, and whether the added complexity pays for itself. Reconsider when new evidence arrives.

Compare credible options at the level of the actual workflow:

- Process change or existing tools for unclear ownership, inconsistent inputs, or reusable guidance.
- Power Automate for stable triggers, rules, notifications, routing, approvals, and repeatable system actions. Check connector access, identity, licensing, and tenant policies with the owner before treating the flow as feasible. Consider retries and duplicate actions when a flow writes data.
- An AI assistant or agent for interpretation, retrieval from approved sources, drafting, or selecting among bounded tools. Define what it can read, suggest, and do. Identify how people verify outputs and when the agent should hand off.
- A combined approach when the model handles an ambiguous step and a rules-based flow handles predictable actions or approval gates.

When a workflow depends on values buried in emails or documents, define the fields the next step needs and what counts as a valid value. For a predictable line like `Invoice total: USD 1,250.00`, consider a script or flow that searches for the label and parses the amount and currency. If senders use different wording or the message contains several amounts, consider model-based extraction that uses context to identify the intended value. A model can return structured fields for a flow to use. An agent is useful when the task also requires choosing among tools or taking different next steps based on the evidence.

Check the extracted values against the source and validate their format before writing them to a system. Leave missing values blank and route ambiguous or invalid cases for review. Compare approaches on representative inputs, including messages with multiple amounts, missing fields, or quoted email threads.

Sketch the recommended path from trigger through result. Identify systems and data, what each person or component does, who owns operation and support, what happens on failure, and which enterprise constraints affect the decision. Consider identity and access, approved data movement, environments, and monitoring in proportion to the concept. Verify product or tenant capabilities that the recommendation depends on, or flag them for confirmation.

Return a concise concept with the recommendation and rationale, the strongest alternative, the proposed workflow, decision-critical assumptions, and the smallest validation step. Define what a good result would look like against the current workflow. Stay at concept level unless implementation is requested.

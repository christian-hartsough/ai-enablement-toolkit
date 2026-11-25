# AI Enablement Toolkit

A work-in-progress collection of reusable AI workflows for identifying and assessing business opportunities. Each skill is available for Codex and Claude Code; the instructions are intentionally matched so they can be refined together.

## Starter skills

- **discover-use-case:** Turn a description of a business workflow into a grounded opportunity brief.
- **assess-ai-opportunity:** Assess a defined opportunity and propose a proportionate next step.
- **technical-solution-concept:** Compare practical ways to improve a workflow and outline a concept to validate.

## Workflow capture

Use the [workflow capture template](templates/process-capture.md) after a conversation to record how the work happens and where people get stuck. Keep filled copies in your private notes.

## From workflow notes to a solution concept

Start with Workflow Capture. Use discovery and assessment as needed to clarify the opportunity. Then provide a shareable summary to the technical thinking partner to develop a concept. Include any solution you already have in mind and ask the agent to pressure-test it.

- **Codex** — Ask Codex to use the `technical_thinking_partner` agent with your workflow summary. Its project configuration tells it to read the Concept skill.
- **Claude Code** — Ask Claude to use the `technical-thinking-partner` agent with the same summary. Its project configuration preloads the Concept skill.

For example, if people repeatedly ask for DAX help, the thinking partner can compare a searchable guide, an advisory Power BI companion, and automated intake or routing. It should explain what each option would solve and what evidence would justify a pilot.

## Use

Open this repository in the relevant assistant. Codex project skills are in `.agents/skills/`; Claude Code project skills are in `.claude/skills/`. Invoke the skill by name or ask for the relevant task. Provide the workflow description, interview notes, or opportunity information you are authorized to share. Both assistants may also select skills automatically when relevant.

These are initial drafts, not evidence of measured outcomes. Review generated work with the people who understand the process, validate claims, and adapt the workflow to your organization's policies. Keep the paired versions aligned when editing.

## Example

“Help me discover an AI use case: business users often struggle to build Power BI models and DAX measures, and experienced analysts answer repeated questions.” The discovery skill should distinguish those supplied facts from assumptions, identify missing evidence, and propose a way to validate the opportunity. The assessment skill can then compare the opportunity's potential value and feasibility.

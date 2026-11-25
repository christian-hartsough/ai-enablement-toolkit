# AI Enablement Toolkit

A work-in-progress collection of reusable AI workflows for identifying and assessing business opportunities. Each skill is available for Codex and Claude Code; the instructions are intentionally matched so they can be refined together.

## Starter skills

- **discover-use-case:** Turn a description of a business workflow into a grounded opportunity brief.
- **assess-ai-opportunity:** Assess a defined opportunity and propose a proportionate next step.

## Use

Open this repository in the relevant assistant. Codex project skills are in `.agents/skills/`; Claude Code project skills are in `.claude/skills/`. Invoke the skill by name or ask for the relevant task. Provide the workflow description, interview notes, or opportunity information you are authorized to share. Both assistants may also select skills automatically when relevant.

These are initial drafts, not evidence of measured outcomes. Review generated work with the people who understand the process, validate claims, and adapt the workflow to your organization's policies. Keep the paired versions aligned when editing.

## Example

“Help me discover an AI use case: business users often struggle to build Power BI models and DAX measures, and experienced analysts answer repeated questions.” The discovery skill should distinguish those supplied facts from assumptions, identify missing evidence, and propose a way to validate the opportunity. The assessment skill can then compare the opportunity's potential value and feasibility.

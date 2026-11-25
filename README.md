# AI Enablement Toolkit

A toolkit for capturing how people work and developing a technical solution concept.

## 1. Workflow Capture

Use the [workflow capture template](templates/process-capture.md) after a conversation to record how the work happens and where people get stuck. Keep filled copies in your private notes.

## 2. Technical Thinking Partner

Open the toolkit in Codex or Claude Code. Give the Technical Thinking Partner a shareable summary of the workflow and any proposed solution. The agent uses the Technical Solution Concept skill to challenge assumptions, compare options, and suggest a way to validate the concept.

- **Codex** — Ask Codex to use the `technical_thinking_partner` agent with your workflow summary. Its project configuration tells it to read the Concept skill.
- **Claude Code** — Ask Claude to use the `technical-thinking-partner` agent with the same summary. Its project configuration preloads the Concept skill.

For example, if people repeatedly ask for DAX help, the thinking partner can compare a searchable guide, an advisory Power BI companion, and automated intake or routing. It should explain what each option would solve and what evidence would justify a pilot.

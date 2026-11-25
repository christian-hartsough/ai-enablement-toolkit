# AI Enablement Toolkit

A toolkit for capturing how people work, exploring solutions, and writing up a use case. Choose [Claude](Claude/) or [Codex](Codex/).

## 1. Workflow Capture

Fill in the **Workflow Capture** template after a conversation to record how the work happens and where people get stuck. Keep filled copies in your private notes.

## 2. Solution Thinking Partner

Start a session from the folder for your tool. Bring a shareable workflow summary, a rough idea, or a design question. The **Solution Thinking Partner** uses the **Technical Solution Concept** skill to explore AI and conventional options, challenge assumptions, and discuss the principles and tradeoffs that matter to your decision.

- In **Claude Code**, open `Claude/` and ask for the `solution-thinking-partner` agent.
- In **Codex**, open `Codex/` and ask for the `solution_thinking_partner` agent.

### Optional draw.io integration

Set up the draw.io plugin for Codex CLI or Claude Code to create editable `.drawio` files. [Official draw.io setup](https://www.drawio.com/docs/manual/generate/drawio-mcp-server/#create-diagram-files-in-your-project)

Try asking “Sketch the two invoice extraction options in draw.io. Show how a script and an AI extractor feed the same validation and approval steps.”

## 3. Use Case

Turn the workflow notes and solution discussion into a short brief for someone deciding whether to move the idea forward. Record the problem, proposed solution, expected value, and next step. Add details such as a workflow sketch or pilot plan when useful.

## Files by tool

| Piece | Claude | Codex |
| --- | --- | --- |
| **Workflow Capture** · Blank notes template | [Template](Claude/Workflow%20Capture.md) | [Template](Codex/Workflow%20Capture.md) |
| **Solution Thinking Partner** · Agent instructions | [Agent](Claude/.claude/agents/solution-thinking-partner.md) | [Agent](Codex/.codex/agents/solution_thinking_partner.toml) |
| **Technical Solution Concept** · The method the agent follows | [Skill](Claude/.claude/skills/technical-solution-concept/SKILL.md) | [Skill](Codex/.agents/skills/technical-solution-concept/SKILL.md) |
| **Use Case** · Brief for a proposed solution | [Template](Claude/Use%20Case%20Template.md) | [Template](Codex/Use%20Case%20Template.md) |

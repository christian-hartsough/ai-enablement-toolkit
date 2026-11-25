# AI Enablement Toolkit

A two-step toolkit for capturing how people work and developing a technical solution concept. Choose [Claude](Claude/) or [Codex](Codex/).

## 1. Workflow Capture

Fill in the **Workflow Capture** template after a conversation to record how the work happens and where people get stuck. Keep filled copies in your private notes.

## 2. Technical Thinking Partner

Start a session from the folder for your tool. Give the **Technical Thinking Partner** a shareable workflow summary and any idea you want it to pressure-test. It uses the **Technical Solution Concept** skill to compare options and suggest what to validate.

- In **Claude Code**, open `Claude/` and ask for the `technical-thinking-partner` agent.
- In **Codex**, open `Codex/` and ask for the `technical_thinking_partner` agent.

## Files by tool

| Piece | Claude | Codex |
| --- | --- | --- |
| **Workflow Capture** · Blank notes template | [Template](Claude/Workflow%20Capture.md) | [Template](Codex/Workflow%20Capture.md) |
| **Technical Thinking Partner** · Agent instructions | [Agent](Claude/.claude/agents/technical-thinking-partner.md) | [Agent](Codex/.codex/agents/technical_thinking_partner.toml) |
| **Technical Solution Concept** · The method the agent follows | [Skill](Claude/.claude/skills/technical-solution-concept/SKILL.md) | [Skill](Codex/.agents/skills/technical-solution-concept/SKILL.md) |

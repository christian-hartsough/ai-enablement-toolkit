# AI Enablement Toolkit

A toolkit for business teams to decide where AI or a simpler change could improve their work.

- **Facilitator** captures how the work happens and runs the Solution Thinking Partner.
- **Business users** describe the workflow, explain where it gets stuck, and review proposed changes.
- **Workflow owner** reviews the use case brief and decides what the team will do next.

## 1. Workflow Capture

After talking with the people who do the work, the facilitator fills in **Workflow Capture** to record what happens today and where the process gets stuck. Keep filled copies in private notes.

## 2. Solution Thinking Partner

The facilitator brings a shareable workflow summary to the **Solution Thinking Partner**. Its **Technical Solution Concept** skill helps compare options, challenge assumptions, and identify what evidence could change the recommendation.

## 3. Use Case

Write up the recommendation in the fillable **Use Case Form**. Business users can fill it in directly in Word or ask the facilitator to use **Use Case Guide**. Record the decision, next action, and owner so the workflow owner can see who will do what.

### Optional pilot handoff

When the workflow owner chooses to pilot or roll out a change, use the **Adoption and Training Plan** to agree on who will try it, how they’ll learn it, and when the team will review the results. Fill it in directly in Word or ask the facilitator to use **Use Case Guide**.

## Tool setup

Open the folder for your tool and start a session there. The setup guides include example prompts for [Claude](Claude/How%20to%20Use%20the%20Toolkit.md) and [Codex](Codex/How%20to%20Use%20the%20Toolkit.md).

- In **Claude Code**, open `Claude/` and ask for the `solution-thinking-partner` agent.
- In **Codex**, open `Codex/` and ask for the `solution_thinking_partner` agent.

### Optional draw.io integration

Set up the draw.io plugin for Codex CLI or Claude Code to create editable `.drawio` files. [Official draw.io setup](https://www.drawio.com/docs/manual/generate/drawio-mcp-server/#create-diagram-files-in-your-project)

Try asking “Sketch the two invoice extraction options in draw.io. Show how a script and an AI extractor feed the same validation and approval steps.”

## Files by tool

| Piece | Claude | Codex |
| --- | --- | --- |
| **Workflow Capture** · Blank notes template | [Template](Claude/Workflow%20Capture.md) | [Template](Codex/Workflow%20Capture.md) |
| **Solution Thinking Partner** · Agent instructions | [Agent](Claude/.claude/agents/solution-thinking-partner.md) | [Agent](Codex/.codex/agents/solution_thinking_partner.toml) |
| **Technical Solution Concept** · The method the agent follows | [Skill](Claude/.claude/skills/technical-solution-concept/SKILL.md) | [Skill](Codex/.agents/skills/technical-solution-concept/SKILL.md) |
| **Use Case Guide** · Examples and help filling in both Word forms | [Skill](Claude/.claude/skills/use-case-guide/SKILL.md) | [Skill](Codex/.agents/skills/use-case-guide/SKILL.md) |
| **Use Case** · Brief for a proposed solution | [Template](Claude/Use%20Case%20Template.md) | [Template](Codex/Use%20Case%20Template.md) |
| **Use Case Form** · Fillable Word document | [Word form](Claude/Use%20Case%20Form.docx) | [Word form](Codex/Use%20Case%20Form.docx) |
| **Adoption and Training Plan** · Optional pilot or rollout handoff | [Word form](Claude/Adoption%20and%20Training%20Plan.docx) | [Word form](Codex/Adoption%20and%20Training%20Plan.docx) |

## Maintaining the toolkit

`Claude/` and `Codex/` are generated from `source/`. Edit files in `source/`, then run `python tools/sync.py` and commit both. CI fails if the tool folders drift or a Word form stops matching its field list. See [Repository Structure](Repository%20Structure.md) for the layout and the reasoning behind it.

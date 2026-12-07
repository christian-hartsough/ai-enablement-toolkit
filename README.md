# AI Enablement Toolkit

A toolkit for business teams to decide where AI or a simpler change could improve their work.

- **Facilitator** captures how the work happens and works with the Solution Thinking Partner.
- **Business users** describe the workflow, explain where it gets stuck, and review proposed changes.
- **Workflow owner** reviews the use case brief and decides what the team will do next.

The **Solution Thinking Partner** is an AI agent that can help with every step below. Start wherever you are, and it will suggest what comes next. You can also complete any template or form on your own. For each person's actions at every step, see **Who does what** in the setup guide for [Claude](Claude/How%20to%20Use%20the%20Toolkit.md#who-does-what) or [Codex](Codex/How%20to%20Use%20the%20Toolkit.md#who-does-what).

## 1. Workflow Capture

After talking with the people who do the work, the facilitator fills in **Workflow Capture** to record what happens today and where the process gets stuck. The agent can suggest questions before the conversation and organize your notes afterward. Keep filled copies in private notes and share only what the agent needs.

## 2. Explore solutions

The facilitator brings a shareable workflow summary to the agent. It helps compare options, challenge assumptions, and identify what evidence could change the recommendation.

## 3. Use Case

Write up the recommendation in the fillable **Use Case Form**. Business users can fill it in directly in Word, or the facilitator can ask the agent to draft the entries or produce a completed copy. Record the decision, next action, and owner so the workflow owner can see who will do what.

## 4. Pilot handoff

When the workflow owner chooses to pilot or roll out a change, use the **Adoption and Training Plan** to agree on who will try it, how they’ll learn it, and when the team will review the results. Fill it in directly in Word or ask the agent to draft it from the completed use case.

## 5. Value realization

After the owner continues or rolls out, use the **Value Realization Scorecard** for a one-month review: kickoff with the team, check-ins at two and four weeks, then decide whether to widen, pull the plug, change and retry, or invest more. Track adoption, seats, time saved, quality or outcome, and high-level cost vs. savings.

## Tool setup

Clone this repository, then add the agent and its skills to your project folder from the repository root:

```text
python tools/install.py claude <project-folder>
python tools/install.py codex <project-folder>
```

Start a session in that project and ask for `solution-thinking-partner` in Claude Code or `solution_thinking_partner` in Codex. To make the agent available in every project instead, use `--personal` in place of the folder. To try it without installing, open the `Claude/` or `Codex/` folder directly.

The setup guide covers every option, including claude.ai, along with updating and troubleshooting. Read it for [Claude](Claude/How%20to%20Use%20the%20Toolkit.md#set-up) or [Codex](Codex/How%20to%20Use%20the%20Toolkit.md#set-up).

### Optional draw.io integration

Set up the draw.io plugin for Codex CLI or Claude Code to create editable `.drawio` files. [Official draw.io setup](https://www.drawio.com/docs/manual/generate/drawio-mcp-server/#create-diagram-files-in-your-project)

Try asking “Sketch the two invoice extraction options in draw.io. Show how a script and an AI extractor feed the same validation and approval steps.”

## Files by tool

| Piece | Claude | Codex |
| --- | --- | --- |
| **Workflow Capture** · Blank notes template | [Template](Claude/Workflow%20Capture.md) | [Template](Codex/Workflow%20Capture.md) |
| **Solution Thinking Partner** · The agent that helps at each step | [Agent](Claude/.claude/agents/solution-thinking-partner.md) | [Agent](Codex/.codex/agents/solution_thinking_partner.toml) |
| **Use Case** · Brief for a proposed solution | [Template](Claude/Use%20Case%20Template.md) | [Template](Codex/Use%20Case%20Template.md) |
| **Use Case Form** · Fillable Word document | [Word form](Claude/Use%20Case%20Form.docx) | [Word form](Codex/Use%20Case%20Form.docx) |
| **Adoption and Training Plan** · Optional pilot or rollout handoff | [Word form](Claude/Adoption%20and%20Training%20Plan.docx) | [Word form](Codex/Adoption%20and%20Training%20Plan.docx) |
| **Value Realization Scorecard** · One-month review after rollout | [Word form](Claude/Value%20Realization%20Scorecard.docx) · [Markdown](Claude/Value%20Realization%20Scorecard.md) | [Word form](Codex/Value%20Realization%20Scorecard.docx) · [Markdown](Codex/Value%20Realization%20Scorecard.md) |

## Maintaining the toolkit

`Claude/` and `Codex/` are generated from `source/`. Edit files in `source/`, then run `python tools/sync.py` and commit both. CI fails if the tool folders drift or a Word form stops matching its field list. See [Repository Structure](Repository%20Structure.md) for the layout, the skills the agent uses, and the reasoning behind it. See [Test Structure](Test%20Structure.md) for what the tests check and why.

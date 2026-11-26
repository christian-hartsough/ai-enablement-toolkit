# How to Use the AI Enablement Toolkit

Use this kit to turn a conversation about someone’s work into a decision the team can act on. The facilitator captures the workflow and runs the agent. Business users describe the work and review the options. The workflow owner decides what moves forward.

- **Templates** give you places to capture the workflow and write up the use case.
- **Solution Thinking Partner** is the agent you talk to. It helps develop promising ideas and challenges assumptions that could change the decision.
- **Technical Solution Concept** is the skill the agent uses to compare options.
- **Use Case Guide** is the skill the agent uses to help complete the Word forms.

## Bring the kit to your work

Clone or download the repository. Start a session with the toolkit’s `Codex/` folder as the working directory in Codex, or its `Claude/` folder in Claude Code. Both folders contain the same templates and the agent and skill files for that tool. In Codex, ask for `solution_thinking_partner`. In Claude Code, ask for `solution-thinking-partner`.

You can stay in the toolkit folder while working on a use case for another team or project. Paste a shareable workflow summary or provide a file you want the agent to read. Keep completed notes and use cases in the location you use for that work. If you start a fresh session, bring the workflow summary and any decisions you already made.

## 1. Capture the workflow

After speaking with the person who does the work, fill in a copy of the [Workflow Capture template](Workflow%20Capture.md). Note what starts the work, how it moves through people and systems, where it gets stuck, and what a good result looks like. Keep the full notes in your private workspace and share the relevant details with the agent.

## 2. Explore solutions with the partner

Give the agent your summary and any idea you already have. Ask it to explain what holds up, compare the strongest alternatives, and identify what evidence would change its recommendation. If a diagram would help, ask for an editable draw.io sketch once the optional integration is set up.

> Use the Solution Thinking Partner. Our team manually copies invoice totals from emails. Help me compare a parsing rule with AI extraction. Tell me where each would fail and what sample we should test before choosing.

## 3. Write up the use case

When you have a direction to recommend, fill in a working copy of the [Use Case Form](Use%20Case%20Form.docx) yourself or ask the agent to use Use Case Guide. Record the decision, next action, and owner in **Next step**. You can ask for draft entries in chat or for a populated Word copy.

> Use the Use Case Guide to help me fill in the Word form based on our discussion. Flag anything I still need to confirm, then give me a completed Word copy.

## Optional pilot handoff

When the workflow owner decides to pilot or roll out a change, the facilitator or owner can fill in the [Adoption and Training Plan](Adoption%20and%20Training%20Plan.docx) in Word or ask the agent to use Use Case Guide. Use it to identify participants, plan training and support, and agree on what to measure and when to review it.

> Use the Use Case Guide to draft our Adoption and Training Plan from the use case we just completed. Give me a completed Word copy.

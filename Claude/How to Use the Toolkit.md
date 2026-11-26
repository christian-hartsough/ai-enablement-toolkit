# How to Use the AI Enablement Toolkit

Use this kit to turn a conversation about someone’s work into a use case you can discuss with the team. You capture how the work happens, work through solution options with the agent, and write up what you recommend testing.

- **Templates** give you places to capture the workflow and write up the use case.
- **Solution Thinking Partner** is the agent you talk to. It helps develop promising ideas and challenges assumptions that could change the decision.
- **Technical Solution Concept** is the skill the agent uses to compare options. It also helps fill in the current Use Case Template when asked.

## Bring the kit to your work

Clone or download the repository. Start a session with the toolkit’s `Codex/` folder as the working directory in Codex, or its `Claude/` folder in Claude Code. Both folders contain the same templates and the agent and skill files for that tool. In Codex, ask for `solution_thinking_partner`. In Claude Code, ask for `solution-thinking-partner`.

You can stay in the toolkit folder while working on a use case for another team or project. Paste a shareable workflow summary or provide a file you want the agent to read. Keep completed notes and use cases in the location you use for that work. If you start a fresh session, bring the workflow summary and any decisions you already made.

## 1. Capture the workflow

After speaking with the person who does the work, fill in a copy of the [Workflow Capture template](Workflow%20Capture.md). Note what starts the work, how it moves through people and systems, where it gets stuck, and what a good result looks like. Keep the full notes in your private workspace and share the relevant details with the agent.

## 2. Explore solutions with the partner

Give the agent your summary and any idea you already have. Ask it to explain what holds up, compare the strongest alternatives, and identify what evidence would change its recommendation. If a diagram would help, ask for an editable draw.io sketch once the optional integration is set up.

> Use the Solution Thinking Partner. Our team manually copies invoice totals from emails. Help me compare a parsing rule with AI extraction. Tell me where each would fail and what sample we should test before choosing.

## 3. Write up the use case

When you have a direction worth testing, open the [Use Case Template](Use%20Case%20Template.md) and fill it in yourself or ask the same agent to help. Use the discussion to capture the problem, proposed solution, expected value, and next step. Include optional details where they help someone make a decision. Ask for draft entries in chat or point the agent to a working copy.

> Help me fill in the existing Use Case Template using our discussion. Capture the proposed approach, how we’ll measure success, and what we still need to confirm.

## Planned additions

The current kit uses an editable Markdown template and the Technical Solution Concept skill for the write-up. The planned **Use Case Guide** skill will focus on helping users complete an editable **Word form** they can also fill in on their own.

# How to Use the AI Enablement Toolkit

Use this kit to turn a conversation about someone’s work into a decision the team can act on. The facilitator captures the workflow and works with the agent. Business users describe the work and review the options. The workflow owner decides what moves forward.

- **Templates and forms** give you places to capture the workflow, write up the use case, and plan a pilot.
- **Solution Thinking Partner** is the agent you talk to. It can help with every step below, from preparing interview questions to producing completed Word forms. Start wherever you are, and it will suggest what comes next. You can also complete any template or form on your own.

## Who does what

The agent drafts, compares, and organizes. People hold the conversations, confirm the facts, and make every decision.

| Step | Facilitator | Business users | Workflow owner |
| --- | --- | --- | --- |
| **1. Capture the workflow** | Hold the conversation and fill in Workflow Capture. Decide what to share with the agent. Follow up on open questions. | Explain how the work happens, where it gets stuck, and what a good result looks like. Answer follow-up questions. | Name the people the facilitator should talk to. |
| **2. Explore solutions** | Bring the summary to the agent. Gather any evidence it asks for, such as sample emails. | Check whether the proposed options fit the real work. | Flag constraints early, such as budget, systems, or policy. |
| **3. Write the use case** | Complete the Use Case Form, alone or with the agent, and confirm every item flagged as open. | Review the brief for accuracy. | Decide what happens next: pilot, gather more evidence, make a simpler change, or stop. Name who owns the next step. |
| **Pilot (optional)** | Draft the Adoption and Training Plan with the owner. | Take part in the pilot and give feedback. | Approve the plan, review the results, and decide whether to continue, adjust, or stop. |

## Bring the kit to your work

Clone or download the repository. Start a session with the toolkit’s `Codex/` folder as the working directory in Codex, or its `Claude/` folder in Claude Code. Both folders contain the same templates and forms, plus everything the agent needs for that tool. In Codex, ask for `solution_thinking_partner`. In Claude Code, ask for `solution-thinking-partner`.

You can stay in the toolkit folder while working on a use case for another team or project. Paste a shareable workflow summary or provide a file you want the agent to read. Keep completed notes and use cases in the location you use for that work. If you start a fresh session, bring the workflow summary and any decisions you already made.

## 1. Capture the workflow

After speaking with the person who does the work, fill in a copy of the [Workflow Capture template](Workflow%20Capture.md). Note what starts the work, how it moves through people and systems, where it gets stuck, and what a good result looks like. Keep the full notes in your private workspace and share the relevant details with the agent.

The agent can suggest questions before the conversation, then organize what you share into the template and list what you still need to confirm.

> Use the Solution Thinking Partner. I’m meeting the Accounts Payable team about how they enter invoice totals. Suggest questions that cover the Workflow Capture template.

## 2. Explore solutions

Give the agent your summary and any idea you already have. Ask it to explain what holds up, compare the strongest alternatives, and identify what evidence would change its recommendation. If a diagram would help, ask for an editable draw.io sketch once the optional integration is set up.

> Our team manually copies invoice totals from emails. Help me compare a parsing rule with AI extraction. Tell me where each would fail and what sample we should test before choosing.

## 3. Write up the use case

When you have a direction to recommend, fill in a working copy of the [Use Case Form](Use%20Case%20Form.docx) yourself or ask the agent to help. Record the decision, next action, and owner in **Next step**. You can ask for draft entries in chat or for a completed Word copy.

> Help me fill in the Use Case Form based on our discussion. Flag anything I still need to confirm, then give me a completed Word copy.

## Optional pilot handoff

When the workflow owner decides to pilot or roll out a change, the facilitator or owner can fill in the [Adoption and Training Plan](Adoption%20and%20Training%20Plan.docx) in Word or ask the agent to draft it. Use it to identify participants, plan training and support, and agree on what to measure and when to review it.

> Draft our Adoption and Training Plan from the use case we just completed. Give me a completed Word copy.

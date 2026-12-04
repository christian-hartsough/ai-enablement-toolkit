# How to Use the AI Enablement Toolkit

Use this kit to turn a conversation about someone’s work into a decision the team can act on. The facilitator captures the workflow and works with the agent. Business users describe the work and review the options. The workflow owner decides what moves forward.

- **Templates and forms** give you places to capture the workflow, write up the use case, plan a pilot, and track value after rollout.
- **Solution Thinking Partner** is the agent you talk to. It can help with every step below, from preparing interview questions to producing completed Word forms. Start wherever you are, and it will suggest what comes next. You can also complete any template or form on your own.

## Who does what

The agent drafts, compares, and organizes. People hold the conversations, confirm the facts, and make every decision.

| Step | Facilitator | Business users | Workflow owner |
| --- | --- | --- | --- |
| **1. Capture the workflow** | Hold the conversation and fill in Workflow Capture. Decide what to share with the agent. Follow up on open questions. | Explain how the work happens, where it gets stuck, and what a good result looks like. Answer follow-up questions. | Name the people the facilitator should talk to. |
| **2. Explore solutions** | Bring the summary to the agent. Gather any evidence it asks for, such as sample emails. | Check whether the proposed options fit the real work. | Flag constraints early, such as budget, systems, or policy. |
| **3. Write the use case** | Complete the Use Case Form, alone or with the agent, and confirm every item flagged as open. | Review the brief for accuracy. | Decide what happens next: pilot, gather more evidence, make a simpler change, or stop. Name who owns the next step. |
| **Pilot (optional)** | Draft the Adoption and Training Plan with the owner. | Take part in the pilot and give feedback. | Approve the plan, review the results, and decide whether to continue, adjust, or stop. |
| **5. Value realization** | Draft the Value Realization Scorecard; help with kickoff and the two- and four-week reviews. | Use the change, give feedback, and help record results. | Own the one-month review and decide: widen, pull the plug, change and retry, or invest more. |

## Set up

Clone the toolkit repository once on each machine you use. Nothing needs to be uploaded or built for Claude Code or Codex; the installer copies the agent and its skills to where each tool looks for them. Run every command below from the root of the toolkit repository. On some machines the command is `python3` instead of `python`.

| Option | Best for | Command |
| --- | --- | --- |
| **Add to a project** (recommended) | Working on a use case inside your own project folder | `python tools/install.py claude <project-folder>` or `python tools/install.py codex <project-folder>` |
| **Personal install** | Having the agent in every project on this machine | `python tools/install.py claude --personal` or `python tools/install.py codex --personal` |
| **Use from the clone** | Trying the toolkit without installing anything | None. Open the `Claude/` or `Codex/` folder |
| **claude.ai** | Working in the Claude web or desktop app instead of Claude Code | `python tools/install.py claude-ai <output-folder>`, then the steps below |

### Add to a project

The installer adds these to your project folder:

- **Claude Code:** `.claude/agents/solution-thinking-partner.md`, and the skills in `.claude/skills/`
- **Codex:** `.codex/agents/solution_thinking_partner.toml`, and the skills in `.agents/skills/`

Start a session in that project and ask for the agent. In Claude Code, ask for `solution-thinking-partner`. In Codex, ask for `solution_thinking_partner`. Completed forms and notes are written to your project folder.

Only the toolkit’s own skill folders and agent file are replaced. Your other skills and tool settings are left alone. Commit the added files if you want the agent available when you clone the project elsewhere.

### Personal install

The same files go into your home folder instead: `~/.claude/agents/` and `~/.claude/skills/` for Claude Code, or `~/.codex/agents/` and `~/.agents/skills/` for Codex. The agent is then available in every project on that machine. Repeat the install on each machine you use.

### Use from the clone

Open the toolkit’s `Claude/` folder in Claude Code or its `Codex/` folder in Codex. Everything is already in place. Keep your completed notes and forms somewhere else, since this folder is part of the toolkit repository.

### claude.ai

claude.ai has no custom agents, so you use the skills directly, plus the agent’s instructions in a Project. Skills need code execution, which you turn on in claude.ai’s settings.

1. Run `python tools/install.py claude-ai <output-folder>`. It writes `form-guide.zip`, `technical-solution-concept.zip`, and `Project instructions.md`.
2. In claude.ai, upload each ZIP as a custom skill and turn it on. The menu location has moved between app versions; look under **Customize** or **Settings** for **Skills**.
3. Create a Project and paste the contents of `Project instructions.md` into its instructions.
4. Chat inside that Project.

### Update

Run `git pull` in the toolkit repository, then repeat the install command you used. For claude.ai, rebuild the ZIPs and upload them again.

### If the agent doesn’t appear

- **Check the folder.** Start the session in the project folder you installed into, or in one of its subfolders inside the same repository.
- **Claude Code:** Run `/skills` to check that `form-guide` and `technical-solution-concept` are listed. If they’re missing, run `/reload-skills` or start a new session.
- **Codex:** Start a new session after installing. If Codex asks whether to trust the project folder, trust it so the project’s settings load.
- **Forms aren’t filling in:** The form filler needs Python 3 on the machine.

When you’re working on a use case, paste a shareable workflow summary or point the agent at a file. If you start a fresh session, bring the summary and any decisions you’ve already made.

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

## 5. Value realization

When the owner continues or rolls out after the pilot, fill in the [Value Realization Scorecard](Value%20Realization%20Scorecard.docx) (or the [Markdown copy](Value%20Realization%20Scorecard.md)) yourself or ask the agent to help.

1. **Kickoff** — Meet the pilot team: why you’re doing this, how to use the new tool or workflow, and how to give feedback. Lock a baseline.
2. **One month** — Run it. Meet at **two weeks** and **four weeks**. Record adoption, seats assigned vs. used, time saved, quality or outcome, high-level cost vs. savings, and feedback. A shared sheet or Teams list is enough.
3. **Decide** — At four weeks, choose one path: **widen**; **pull the plug** after an exec review; **change and retry**; or **invest more**.

Skip NPS surveys and vanity AI stats such as prompt counts, tokens, model calls, or click dashboards.

> Draft our Value Realization Scorecard from the adoption plan and use case. Give me a completed Word copy.

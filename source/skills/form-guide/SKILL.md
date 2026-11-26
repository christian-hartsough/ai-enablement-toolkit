---
name: form-guide
description: Complete the toolkit's Word forms, the Use Case Form and the Adoption and Training Plan, from workflow notes, a solution discussion, or a partial draft. Drafts entries in chat or writes a completed Word copy.
---

# Complete the toolkit's Word forms

## Use Case Form

Use `assets/Use Case Form.docx` in this skill's folder, or the user's own copy if they have one. Gather the Workflow Capture notes, any solution decisions, and any entries the user already drafted. Reuse what is known. Ask the smallest set of questions that would clarify the brief. If the approach is still open, record it as a candidate or ask whether the user wants to explore options with Technical Solution Concept.

Work through the Word fields in this order. The invoice examples are illustrative. Use the user's own facts in the brief.

{{USE_CASE_FIELD_TABLE}}

Fit the decision, action, and owner in the existing **Next step** field. Use the user's decision if they have made one. Mark a recommendation as proposed and identify any decision or owner still open.

- **Pilot.** The Accounts Payable lead will run a small trial on representative emails and compare incorrect totals with manual entry.
- **Gather more evidence.** The Accounts Payable lead will sample recent emails and verify how often the total follows a consistent format.
- **Pursue a simpler change.** The Accounts Payable lead will provide a standard email template with a labeled invoice total and check whether suppliers use it.

Draft in plain business language. Check every field for coverage. Mark missing facts as open, distinguish expected benefits from results, and preserve decisions the user already made. Give the user labeled entries in chat when they want guidance or text to paste.

## Adoption and Training Plan

When the workflow owner has chosen to pilot or roll out a change, help complete `assets/Adoption and Training Plan.docx` in this skill's folder, or the user's own copy. Start from the use case brief, especially the proposed solution, success measures, and next step. Keep the plan small enough for one pilot. The invoice examples are illustrative.

{{ADOPTION_PLAN_FIELD_TABLE}}

Keep the success measures consistent with the use case brief. Mark missing names, dates, and baselines as open.

## Templates

`assets/` also holds the Markdown versions: `Workflow Capture.md` for interview notes and `Use Case Template.md` for a use case brief. Copy them into the user's project folder when they want to work in Markdown instead of Word.

## Write a completed Word copy

If the user asks for a completed Word copy of either form, use [the form filler](scripts/fill_form.py) with Python 3. Prepare a UTF-8 JSON object containing the final field text, keyed by the form's field keys. Omit unknown fields so existing entries or blank placeholders remain.

{{FORM_FIELD_KEYS}}

Run the command from the user's project folder. `<skill-folder>` is the folder that contains this SKILL.md: `.claude/skills/form-guide` (Claude Code) or `.agents/skills/form-guide` (Codex) in the project, or the same path under the home folder for a personal install. In claude.ai, it's wherever the uploaded skill is available. Replace `<skill-folder>` with that path, and the other paths with the draft JSON and a new output path. Write the draft JSON and the completed copy in the user's project folder, never inside the skill folder.

```text
python "<skill-folder>/scripts/fill_form.py" "<skill-folder>/assets/Use Case Form.docx" "draft-fields.json" "Completed Use Case.docx"
```

Use the blank form from `assets/` or the user's existing copy as input. The script writes a separate copy, preserves the form controls, rejects keys the form does not contain, and requires a single line for short fields such as the use case name. Link the completed copy and identify any open fields. If writing the document is unavailable, give the user the labeled draft entries to paste into Word.

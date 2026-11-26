---
name: use-case-guide
description: Help a business user complete the toolkit's Use Case Form from workflow notes, a solution discussion, or a partial draft.
---

# Guide a use case write-up

Use the existing `Use Case Form.docx` in this skill's platform folder. Gather the Workflow Capture notes, any solution decisions, and any entries the user already drafted. Reuse what is known. Ask the smallest set of questions that would clarify the brief. If the approach is still open, record it as a candidate or ask whether the user wants to explore options with Technical Solution Concept.

Work through the six Word fields in this order. The invoice examples are illustrative. Use the user's own facts in the brief.

| Form field | What to capture | Example |
| --- | --- | --- |
| Use case name | A short name that identifies the workflow and proposed change. | Extract invoice totals from email |
| Team or workflow owner | The team or role responsible for the workflow. Mark tentative ownership. | Accounts Payable |
| Problem and users | Who does the work, what they need to accomplish, and where the current process falls short. Include frequency, effort, or impact when known. | Accounts Payable staff copy invoice totals from supplier emails into the approval queue. Formats vary, so staff sometimes have to check which amount is the total. |
| Proposed solution | What would change, what people or tools would do, and why the approach fits. State when a person takes over if relevant. | Extract the amount and currency from predictable email formats using a parsing rule. Send ambiguous messages to a reviewer before approval. |
| Expected value and success | What should improve, how to measure it, and any known baseline or target. Label estimates and proposed targets. | Compare time per invoice and the number of incorrect totals with manual entry. Establish the manual baseline during the pilot. |
| Next step | Record the decision or recommendation, the next action, and who owns it. Note anything that could change the decision. | **Gather more evidence.** The Accounts Payable lead will sample recent emails and verify how often the total follows a consistent format. |

Fit the decision, action, and owner in the existing **Next step** field. Use the user's decision if they have made one. Mark a recommendation as proposed and identify any decision or owner still open.

- **Pilot.** The Accounts Payable lead will run a small trial on representative emails and compare incorrect totals with manual entry.
- **Gather more evidence.** The Accounts Payable lead will sample recent emails and verify how often the total follows a consistent format.
- **Pursue a simpler change.** The Accounts Payable lead will provide a standard email template with a labeled invoice total and check whether suppliers use it.

Draft in plain business language. Check all six fields for coverage. Mark missing facts as open, distinguish expected benefits from results, and preserve decisions the user already made. Give the user labeled entries in chat when they want guidance or text to paste.

If the user asks for a completed Word copy, use [the form filler](scripts/fill_use_case.py) with Python 3. Prepare a UTF-8 JSON object containing the final field text, keyed by `use_case_name`, `workflow_owner`, `problem`, `solution`, `success`, and `next_step`. Omit unknown fields so existing entries or blank placeholders remain. Run the command from the platform folder, replacing paths with the actual input, draft JSON, and a new output path.

```text
python <skill-folder>/scripts/fill_use_case.py "Use Case Form.docx" "draft-fields.json" "Completed Use Case.docx"
```

Use the blank form or the user's existing copy as input. The script writes a separate copy and preserves the form controls. Link the completed copy and identify any open fields. If writing the document is unavailable, give the user the labeled draft entries to paste into Word.

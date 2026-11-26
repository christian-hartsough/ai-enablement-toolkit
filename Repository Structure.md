# Repository Structure

This page explains how the repository is laid out, why it's laid out that way, and which alternatives we considered and rejected. Read it before you change anything in `source/`, `tools/`, or the tool folders.

## The short version

- **Edit `source/` only.** It holds the one copy of every template, form, skill, and agent instruction.
- **Run `python tools/sync.py`** to rebuild `Claude/` and `Codex/` from it.
- **Commit both** the source change and the regenerated tool folders.
- **CI checks the rest.** It fails if a tool folder drifts from `source/` or a Word form stops matching its field list.

## Layout

```text
ai-enablement-toolkit/
├── README.md                    What the toolkit is and how to start
├── Repository Structure.md      This page
├── source/                      The single place to edit content
│   ├── How to Use the Toolkit.md
│   ├── Workflow Capture.md
│   ├── Use Case Template.md     Field sections are generated, see below
│   ├── Use Case Form.docx
│   ├── Adoption and Training Plan.docx
│   ├── form-fields.json         Field list for both Word forms
│   ├── agent/                   Solution Thinking Partner instructions
│   │   ├── description.txt      One-line description used by both tools
│   │   ├── instructions.md      Shared body of the agent's instructions
│   │   ├── intro-claude.md      How the Claude agent finds its skills
│   │   └── intro-codex.md       How the Codex agent finds its skills
│   └── skills/
│       ├── technical-solution-concept/SKILL.md
│       └── form-guide/
│           ├── SKILL.md         Field tables are generated, see below
│           └── scripts/fill_form.py
├── Claude/                      Generated. Open this folder in Claude Code
│   ├── (shared templates and forms)
│   └── .claude/agents/ and .claude/skills/
├── Codex/                       Generated. Open this folder in Codex
│   ├── (shared templates and forms)
│   ├── .codex/agents/
│   └── .agents/skills/
├── tools/sync.py                Builds Claude/ and Codex/ from source/
├── tools/install.py             Copies the agent and skills into a project, your home folder, or claude.ai ZIPs
├── tests/test_toolkit.py        Seven small checks
└── .github/workflows/checks.yml Runs the sync check and tests on every push
```

## Why it's built this way

### Two complete tool folders

Claude Code and Codex each look for skills and agents at fixed paths: `.claude/` for Claude, and `.agents/` and `.codex/` for Codex. Each tool folder is laid out exactly the way that tool expects, so it works when opened directly and is the ready-made copy the installer works from. The cost is duplication, which the next decision deals with.

### Install into your own project

The toolkit is meant to be brought into the project you're working on, so completed forms and notes stay with that work. `tools/install.py` copies the agent and skills from a tool folder into a project, into your home folder (`--personal`), or into ZIPs for claude.ai. It replaces only the toolkit's own skill folders and agent file, so updating is the same command after a `git pull`.

### Skills carry what they need

A skill installed into a project or home folder arrives without the rest of the toolkit. So Form Guide bundles the Word forms and Markdown templates in its own `assets/` folder, copied there by the sync script from `source/`. Its instructions spell out where the skill folder is in each install location and write completed copies to the project folder, never into the skill.

### One source, generated copies

Every shared file used to exist twice, and nothing stopped the two copies drifting apart. Now `source/` is the only place to edit, and `tools/sync.py` copies it into both tool folders. The generated folders stay committed because they are the product. A business user downloading a ZIP from GitHub must get working folders without running a script.

### One field list for the Word forms

The Use Case fields used to be written out in three places: the Markdown template, the Word form, and the skill's field table. `source/form-fields.json` now defines each field once, with its tag, label, guidance, and example. From it, the sync script generates:

- the field sections of `Use Case Template.md`
- the field tables in the Form Guide skill, for both forms
- the list of JSON keys the form filler accepts

The Word forms themselves are still edited by hand in Word. A test confirms that each form's tagged fields match `form-fields.json`, so a renamed, missing, or extra field fails CI instead of silently breaking the agent.

### One agent for every step, skills behind it

People only need to know one thing: the Solution Thinking Partner can help at every step. The README and How-to guide say that and never name skills. Skills are how the agent organizes its own work, so they're named and split for the agent's benefit:

| Skill | What the agent uses it for |
| --- | --- |
| **Technical Solution Concept** | Comparing options, testing ideas, and recommending the smallest step that settles a question |
| **Form Guide** | Drafting entries for, or writing completed copies of, the Use Case Form and the Adoption and Training Plan |

Workflow Capture help (interview questions and organizing notes) is short enough to live in the agent's own instructions.

Both forms share one skill because they share one script and the same drafting rules. Two near-identical skills would duplicate instructions and give the agent a harder choice. The skill is called Form Guide rather than Use Case Guide so its name matches everything it does, which helps the agent pick it for the pilot plan too.

### One agent, two wrappers

Both agents share the same thinking-partner instructions (`source/agent/instructions.md`). Only the parts that are really tool-specific differ: Claude's agent preloads skills through front matter, while Codex's agent names its skills and falls back to the project or personal skill folder if they aren't loaded. Those short paragraphs live in `intro-claude.md` and `intro-codex.md`, and the sync script builds the right file format for each tool.

### One form filler for both forms

`fill_form.py` reads the fillable fields from the Word file itself. Each field is a tagged content control, so the script needs no list of its own. Plain-text controls accept one line and rich-text controls accept several paragraphs. The same script handles the Use Case Form and the Adoption and Training Plan, and would handle a future form with tagged fields without any code change. It uses only the Python standard library and never overwrites an existing file.

### Minimal tests

The tests check only what can quietly break the toolkit:

1. The tool folders match `source/`.
2. Each Word form's fields match `form-fields.json`.
3. Filling a form puts each answer in its own field, clears the placeholders, and keeps every other part of the `.docx`.
4. A short field rejects multi-line text.
5. The generated agent and skill files are valid YAML or TOML, skill names match their folders, and descriptions fit claude.ai's 200-character limit.
6. Installing into a project uses each tool's documented paths, removes files the toolkit no longer ships, and leaves your own skills alone.
7. claude.ai ZIPs have the skill folder at their root.

The expected paths are written out in the tests instead of read from the scripts, so a wrong path in a script fails the test instead of agreeing with it. Each check was proven by planting a matching bug and confirming the tests fail.

They run with the standard library in well under a second.

### Line endings are pinned

`.gitattributes` keeps text files as LF on every machine, including Windows. Without it, a Windows checkout would convert line endings and the byte-for-byte sync check would report false drift.

## What we avoided, and why

| Avoided | Why |
| --- | --- |
| **Installing by symlink** | Symlinks into a project would break on Windows and point back at the clone, so moving or deleting the clone would break every project. The installer copies instead. |
| **Symlinks from the tool folders to `source/`** | Git on Windows checks symlinks out as small text files by default, so the skills would silently break for many business users. ZIP downloads from GitHub don't keep them either. |
| **Making users run a build step** | The tool folders are committed ready to use. Only maintainers run `sync.py`. |
| **Git submodules or a separate package** | That adds clone steps and version management for a handful of text files. |
| **Generating the Word forms from code** | Word layout, shading, and content controls are much easier to design in Word than to rebuild in code, and a code-built form would be hard for non-developers to adjust. We generate the text around the forms and test that the forms match. |
| **Deleting the Markdown template** | Some facilitators work in Markdown notes. Generating its field sections from the shared list removes the drift risk without dropping it. |
| **A templating engine or third-party libraries** | Plain `{{TOKEN}}` replacement and the standard library cover the need. Nothing to install, nothing to upgrade. |
| **A generated-file header in every output** | The templates are copied by end users, so a "do not edit" banner would end up in their working documents. CI catches edits to generated files instead. |
| **A larger test suite or linters** | The risk here is drift, not complex logic. Seven focused checks cover it without slowing anyone down. |
| **Naming skills in user-facing docs** | People talk to the agent, not to skills. Naming skills there adds vocabulary nobody needs and makes renames costly. |
| **Swapping Power Automate for neutral wording** | The audience runs on Microsoft 365, so the specific guidance helps more than a generic list would. |
| **Touching files the toolkit doesn't own** | `sync.py` owns only each tool's skills and agents folders, so a renamed or deleted skill is cleaned up. Tool settings, such as `.claude/settings.local.json`, are left alone. Personal skills belong in your user-level skills folder, not in this repo. |

## Common changes

| To change | Edit | Then |
| --- | --- | --- |
| A template or guide | The file in `source/` | Run `python tools/sync.py` |
| A form field's guidance or example | `source/form-fields.json` | Run the sync |
| A Word form's layout or wording | The `.docx` in `source/`, in Word | Run the sync |
| Add or rename a form field | The `.docx` in `source/` (set the content control's tag) **and** `source/form-fields.json` | Run the sync and the tests |
| The agent's behavior | `source/agent/instructions.md` | Run the sync |
| Add a skill | A new folder under `source/skills/` | Run the sync. It's added to both tools and the Claude agent's skill list |
| Add a new Word form | The `.docx` in `source/`, its name in `SHARED_FILES` and `SKILL_ASSETS` in `tools/sync.py`, and its fields in `form-fields.json` | Run the sync and the tests |
| Update a project that already has the toolkit | Nothing | Run the install command again |

Before committing, run:

```text
python tools/sync.py
python -m unittest discover -s tests
```

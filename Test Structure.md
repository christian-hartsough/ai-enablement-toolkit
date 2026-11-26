# Test Structure

This page explains what the tests check, why they're built the way they are, and which kinds of testing we decided not to do. Read it before you add, change, or remove a test. For the repository layout itself, see [Repository Structure](Repository%20Structure.md).

## The short version

- **Run before committing:** `python tools/sync.py --check` and `python -m unittest discover -s tests`. CI runs both on every push and pull request.
- **Seven tests, one file, standard library only.** They finish in well under a second.
- **They guard against silent breakage:** files drifting apart, a form filled wrongly, or the agent failing to load in Claude Code, Codex, or claude.ai.
- **They're proven, not assumed.** `python tools/check_tests.py` plants 16 realistic bugs one at a time and confirms the tests catch every one.

## Layout

```text
ai-enablement-toolkit/
├── tests/test_toolkit.py        The seven tests
├── tools/check_tests.py         Plants bugs to prove the tests catch them (run by hand)
└── .github/workflows/checks.yml Runs the sync check and the tests in CI
```

## What each test protects

| Test | Fails when | What you'd see otherwise |
| --- | --- | --- |
| `test_tool_folders_match_source` | A file in `Claude/` or `Codex/` doesn't match what `sync.py` builds from `source/`, or a generated folder has a file `source/` no longer has | One tool quietly gets old instructions, forms, or a leftover skill |
| `test_form_fields_match_spec` | A Word form's tagged fields differ from `form-fields.json` in name, order, or single-line versus multi-line type | The agent fills in a field that isn't there, or skips one that is |
| `test_fill_every_field_round_trip` | An answer lands in the wrong field, loses lines, leaves placeholder text, or the `.docx` loses a part such as its styles | A completed Word form with the wrong content, or one that looks broken in Word |
| `test_short_field_rejects_multiple_lines` | The filler accepts several lines for a one-line field | A use case name or owner that spills into extra paragraphs |
| `test_skills_and_agents_are_valid` | A generated agent or skill file isn't valid YAML or TOML, a skill's name doesn't match its folder, a description is empty or over claude.ai's 200-character limit, or the agent doesn't list every skill | The agent or a skill fails to load, or claude.ai rejects the upload |
| `test_install_into_project` | The installer uses the wrong folders for Claude Code or Codex, leaves out a file, keeps a file the toolkit no longer ships, or touches your own skills | The agent doesn't appear in your project, or an update deletes your work |
| `test_claude_ai_bundle` | A claude.ai ZIP doesn't have the skill folder at its root, or the Project instructions still contain Claude Code front matter | claude.ai rejects the upload or the Project gets the wrong instructions |

The CI sync check (`sync.py --check`) repeats the first test, but it prints exactly which files are out of date. That's the quickest fix when CI fails.

## Why the tests are built this way

### Aimed at silent breakage

This toolkit has little complex logic, so the realistic failures are quiet ones: one copy of a file goes stale, a form fills in almost right, or a file a tool can't read never shows an error until someone tries the agent. Each test targets one of those. Nothing tests what can't break on its own.

### Proven by planting bugs

A test that passes might be checking nothing. `tools/check_tests.py` plants realistic bugs one at a time in a temporary copy of the repository and confirms each one makes CI fail. The first time it ran, it found six gaps that the tests then closed, including answers landing in the wrong field and an agent file Claude Code couldn't read. Run it again whenever you change the tests or the code they cover.

### Expected values written in the test

The tests write out each tool's documented folder paths and the 200-character claude.ai limit themselves instead of reading them from the scripts. If a test read its expected paths from `install.py`, a wrong path would pass, because the test would agree with the script. Writing them out means a wrong path fails.

### Distinct answers per field

The round-trip test gives every field its own text and checks each field's content exactly. If every field got the same text, an answer written to the wrong field would still pass.

### Checking what the tools read, not what we wrote

The agent and skill checks read the generated files in `Claude/` and `Codex/`, the files Claude Code and Codex actually load, rather than the source pieces they're built from. A mistake in how the sync assembles them is caught there.

### Standard library only

The tests use `unittest`, `tomllib`, and `minidom`, so there's nothing to install on any machine or in CI. Python 3.11 or later is needed for the TOML check; older versions skip that one check and run the rest.

For YAML, the standard library has no parser, so the test includes a small one for the simple front matter these files use. It rejects anything a real YAML parser would reject in that format, such as an unquoted colon followed by a space. It was checked against a full YAML library on every agent and skill file, and both agreed.

### Temporary folders, no network

Install and fill tests write only to temporary folders that are deleted afterward. Nothing touches your home folder, your projects, or the internet, so the tests are safe to run anywhere and give the same result every time.

## What we avoided, and why

| Avoided | Why |
| --- | --- |
| **pytest or other test libraries** | `unittest` covers seven tests with no install step. A dependency would add setup on every machine for no real gain. |
| **A coverage percentage target** | Coverage measures which lines ran, not whether a bug would be noticed. Planting bugs answers the question that matters. |
| **Running the bug-planting check in CI** | It copies the repository 16 times and its entries are tied to exact lines of code, so routine edits would make CI fail for the wrong reason. It's a tool for checking the tests, run by hand. |
| **Snapshot tests of whole generated files** | The sync check already compares every generated file byte for byte. Snapshots would duplicate it. |
| **Opening forms in Word or LibreOffice in CI** | That needs a large office install in CI. The tests check the form's internal structure, which is where filling can go wrong, and a filled form was confirmed to open in LibreOffice by hand. |
| **Starting real Claude Code, Codex, or claude.ai sessions** | They need accounts, network access, and give different answers each run. The tests check every file against what each tool expects to load instead. |
| **Testing the wording of skills and instructions** | Whether the agent's advice is good is a judgment call, not a pass or fail. Read the instructions and try the agent instead. |
| **Mocks** | Every test uses the real forms, the real scripts, and real files in temporary folders. Mocks would test our assumptions about those files rather than the files themselves. |
| **One test file per script** | Seven short tests are easier to read in one place. Split the file only if it grows enough to be hard to scan. |

## What the tests can't tell you

- **Whether Word opens a filled form.** Covered by structure checks and a manual LibreOffice check, not by CI.
- **Whether a tool actually loads the agent.** Covered by format and path checks. One real session after a big change confirms it.
- **Whether the sync renders text correctly.** The sync check compares the tool folders with fresh sync output, so a rendering mistake passes it. The form, YAML, and TOML checks catch the mistakes that would break something.
- **Paths that a tool changes in a future version.** The expected paths match each tool's documentation today. If a tool moves them, update the paths in the test and in `install.py` together.

## When a test fails

| Failure | Usually means | Fix |
| --- | --- | --- |
| Sync check or `test_tool_folders_match_source` | You edited `source/` without running the sync, or edited a generated file directly | Run `python tools/sync.py`. If you edited a generated file, move the change into `source/` first |
| `test_form_fields_match_spec` | A Word form and `form-fields.json` disagree | Update whichever one is wrong so the tags, order, and field types match |
| `test_skills_and_agents_are_valid` | A description has a colon and a space, is too long, or a skill's name doesn't match its folder | Shorten or reword it in `source/`, then sync |
| Install or claude.ai test | A change to `install.py` broke a path or the ZIP layout | Check the paths against the tool's documentation before changing the test |

## Adding a test

Add one when you find a bug the tests missed, or when you add something that could break silently. Keep it in `tests/test_toolkit.py`, use the standard library, and write out expected values instead of reading them from the code you're testing. Then add a matching planted bug to `tools/check_tests.py` and run it to confirm the new test catches it.

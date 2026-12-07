"""Prove the tests catch real bugs by planting them one at a time.

    python tools/check_tests.py

Each entry below is a realistic mistake. For each one, this script copies the
repository to a temporary folder, plants the bug, regenerates the tool folders
the way a maintainer would, and runs the same checks as CI. Every bug should
be CAUGHT. A "missed" bug means the tests have a gap. "did not apply" means
the code changed and that entry's text needs updating.

Run it when you change the tests or the code they cover. It's not part of CI
because it takes longer and its entries are tied to exact lines of code.
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FILL = "source/skills/form-guide/scripts/fill_form.py"

# (description, file, exact text to replace, replacement)
MUTATIONS = [
    ("Hand-edit a generated file instead of source/", "Claude/Workflow Capture.md", "# Workflow Capture", "# Workflow Capture (edited)"),
    ("Typo a field key in form-fields.json", "source/form-fields.json", '"key": "solution"', '"key": "solutions"'),
    ("Mark a rich-text field as single-line in the spec", "source/form-fields.json", '"key": "problem",\n        "label": "Problem and users",\n        "single_line": false', '"key": "problem",\n        "label": "Problem and users",\n        "single_line": true'),
    ("Filler forgets to clear the placeholder flag", FILL, "properties.removeChild(placeholder)", "pass"),
    ("Filler writes only the first line of an answer", FILL, "for line in value.splitlines():", "for line in value.splitlines()[:1]:"),
    ("Filler drops the single-line check", FILL, "if is_single_line(fields[key]) and len(value.splitlines()) != 1:", "if False:"),
    ("Filler writes answers into the wrong fields", FILL, "        control = fields[key]\n        properties", "        control = fields[list(fields)[(list(fields).index(key) + 1) % len(fields)]]\n        properties"),
    ("Filler drops other parts of the .docx (styles etc.)", FILL, "        for entry in original.infolist():", "        for entry in original.infolist()[:1]:"),
    ("Sync stops bundling form assets into the skill", "tools/sync.py", '"Use Case Form.docx",\n        "Adoption and Training Plan.docx",\n        "Value Realization Scorecard.docx",\n        "Use Case Template.md",', '"Adoption and Training Plan.docx",\n        "Value Realization Scorecard.docx",\n        "Use Case Template.md",'),
    ("Sync stops quoting the agent description (YAML colon bug)", "tools/sync.py", "description: {json.dumps(description)}", "description: {description}"),
    ("Codex agent TOML gets malformed", "tools/sync.py", "developer_instructions = \"\"\"\\n{instructions}\\n\"\"\"", "developer_instructions = \"\"\"\\n{instructions}\\n\""),
    ("Skill front-matter name no longer matches its folder", "source/skills/form-guide/SKILL.md", "name: form-guide", "name: forms-guide"),
    ("Installer wipes the whole skills folder (deletes your own skills)", "tools/install.py", "        target = destination / layout[\"skills\"] / skill.name\n        if target.exists():\n            shutil.rmtree(target)", "        target = destination / layout[\"skills\"] / skill.name\n        if (destination / layout[\"skills\"]).exists():\n            shutil.rmtree(destination / layout[\"skills\"])"),
    ("Installer skips the agent file", "tools/install.py", "        shutil.copy2(agent, agents / agent.name)\n        written.append(agents / agent.name)", "        pass"),
    ("Codex install broken (wrong skills path)", "tools/install.py", '"skills": ".agents/skills",\n        "agents": ".codex/agents",\n    },\n}', '"skills": ".codex/skills",\n        "agents": ".codex/agents",\n    },\n}'),
    ("claude.ai ZIP puts files at root instead of in the skill folder", "tools/install.py", "bundle.write(file, Path(skill.name) / file.relative_to(skill))", "bundle.write(file, file.relative_to(skill))"),
]


def passes(cmd, folder):
    """True if the command exits cleanly, meaning the bug went unnoticed."""
    return subprocess.run(cmd, cwd=folder, capture_output=True).returncode == 0


def check(desc, rel, old, new):
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "repo"
        shutil.copytree(REPO, work, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        path = work / rel
        text = path.read_text(encoding="utf-8")
        if text.count(old) != 1:
            return "did not apply"
        path.write_text(text.replace(old, new), encoding="utf-8")
        # Bugs in source/ or the scripts reach the tool folders through the
        # sync, as they would for a maintainer who runs it before committing.
        if not rel.startswith(("Claude/", "Codex/")):
            subprocess.run([sys.executable, "tools/sync.py"], cwd=work, capture_output=True)
        unnoticed = (passes([sys.executable, "tools/sync.py", "--check"], work)
                     and passes([sys.executable, "-m", "unittest", "discover", "-s", "tests"], work))
        return "missed" if unnoticed else "CAUGHT"


def main():
    results = [(check(*mutation), mutation[0]) for mutation in MUTATIONS]
    for verdict, desc in results:
        print(f"{verdict:13}  {desc}")
    caught = sum(verdict == "CAUGHT" for verdict, _ in results)
    print(f"\n{caught} of {len(results)} planted bugs caught.")
    return 0 if caught == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())

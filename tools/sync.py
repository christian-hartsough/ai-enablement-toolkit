"""Generate the Claude/ and Codex/ tool folders from source/.

source/ is the only place to edit toolkit content. This script copies it into
each tool's folder at the paths that tool expects, fills generated sections
from source/form-fields.json, and builds each tool's agent file.

    python tools/sync.py          # write the tool folders
    python tools/sync.py --check  # report drift and exit 1 (used by CI)
"""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source"

# Files copied as-is (after token rendering) to the top of each tool folder.
SHARED_FILES = [
    "How to Use the Toolkit.md",
    "Workflow Capture.md",
    "Use Case Template.md",
    "Use Case Form.docx",
    "Adoption and Training Plan.docx",
    "Value Realization Scorecard.md",
    "Value Realization Scorecard.docx",
]

# Shared files bundled into a skill's assets/ folder, so the skill still works
# when it's installed into another project or a personal folder.
SKILL_ASSETS = {
    "form-guide": [
        "Use Case Form.docx",
        "Adoption and Training Plan.docx",
        "Value Realization Scorecard.docx",
        "Use Case Template.md",
        "Value Realization Scorecard.md",
        "Workflow Capture.md",
    ],
}

# Where each tool looks for skills and its agent definition.
TOOLS = {
    "Claude": {
        "skills": ".claude/skills",
        "agent": ".claude/agents/solution-thinking-partner.md",
    },
    "Codex": {
        "skills": ".agents/skills",
        "agent": ".codex/agents/solution_thinking_partner.toml",
    },
}


def read(path):
    return path.read_text(encoding="utf-8")


# ---------------------------------------------------------------------------
# Generated sections, rendered from source/form-fields.json
# ---------------------------------------------------------------------------

def field_table(fields):
    """Markdown table of label / what to capture / example for a skill."""
    rows = ["| Form field | What to capture | Example |", "| --- | --- | --- |"]
    rows += [f"| {f['label']} | {f['capture']} | {f['example']} |" for f in fields]
    return "\n".join(rows)


def template_fields(fields):
    """Markdown template body: short fields as bullets, long ones as sections."""
    blocks = []
    for f in fields:
        if f["single_line"]:
            line = f"- **{f['label']}** —"
            # Consecutive short fields share one bullet list.
            if blocks and blocks[-1].startswith("- **"):
                blocks[-1] += "\n" + line
            else:
                blocks.append(line)
        else:
            # Use Case fields carry form guidance; scorecard fields use capture text.
            body = f.get("guidance") or f["capture"]
            blocks.append(f"## {f['label']}\n\n{body}")
    return "\n\n".join(blocks)


def field_keys(spec):
    """Bullet list naming each form and its JSON keys for the form filler."""
    lines = []
    for form in spec.values():
        keys = ", ".join(f"`{f['key']}`" for f in form["fields"])
        lines.append(f"- **{form['form']}**: {keys}")
    return "\n".join(lines)


def tokens():
    """Map each {{TOKEN}} used in source files to its rendered text."""
    spec = json.loads(read(SOURCE / "form-fields.json"))
    return {
        "{{USE_CASE_TEMPLATE_FIELDS}}": template_fields(spec["use_case"]["fields"]),
        "{{VALUE_REALIZATION_TEMPLATE_FIELDS}}": template_fields(
            spec["value_realization"]["fields"]
        ),
        "{{USE_CASE_FIELD_TABLE}}": field_table(spec["use_case"]["fields"]),
        "{{ADOPTION_PLAN_FIELD_TABLE}}": field_table(spec["adoption_plan"]["fields"]),
        "{{VALUE_REALIZATION_FIELD_TABLE}}": field_table(
            spec["value_realization"]["fields"]
        ),
        "{{FORM_FIELD_KEYS}}": field_keys(spec),
    }


def render(path, values):
    """Return a source file's bytes, with tokens filled in for text files."""
    if path.suffix != ".md":
        return path.read_bytes()
    text = read(path)
    for token, value in values.items():
        text = text.replace(token, value)
    if "{{" in text:
        raise ValueError(f"Unrendered token left in {path.relative_to(ROOT)}")
    return text.encode("utf-8")


# ---------------------------------------------------------------------------
# Agent files: one shared body, wrapped in each tool's format
# ---------------------------------------------------------------------------

def agent_files(skill_names):
    description = read(SOURCE / "agent/description.txt").strip()
    body = read(SOURCE / "agent/instructions.md").strip()

    # Claude Code: Markdown with YAML front matter that preloads the skills.
    claude_intro = read(SOURCE / "agent/intro-claude.md").strip()
    skills_yaml = "\n".join(f"  - {name}" for name in skill_names)
    # A JSON string is a valid double-quoted YAML scalar, so a colon or quote
    # in the description can never break the front matter.
    claude = (
        f"---\nname: solution-thinking-partner\ndescription: {json.dumps(description)}\n"
        f"skills:\n{skills_yaml}\n---\n\n{claude_intro}\n\n{body}\n"
    )

    # Codex: TOML whose instructions tell the agent which skill files to read.
    codex_intro = read(SOURCE / "agent/intro-codex.md").strip()
    instructions = f"{codex_intro}\n\n{body}"
    if '"""' in instructions or '"' in description:
        raise ValueError("Agent text cannot contain quotes that break the TOML.")
    codex = (
        f'name = "solution_thinking_partner"\ndescription = "{description}"\n'
        f'developer_instructions = """\n{instructions}\n"""\n'
    )
    return {"Claude": claude.encode("utf-8"), "Codex": codex.encode("utf-8")}


# ---------------------------------------------------------------------------
# Build, compare, write
# ---------------------------------------------------------------------------

def build():
    """Return {output path: expected bytes} for every generated file."""
    values = tokens()
    skill_dirs = sorted(p for p in (SOURCE / "skills").iterdir() if p.is_dir())
    agents = agent_files([p.name for p in skill_dirs])

    expected = {}
    for tool, paths in TOOLS.items():
        folder = ROOT / tool
        for name in SHARED_FILES:
            expected[folder / name] = render(SOURCE / name, values)
        for skill in skill_dirs:
            for file in sorted(skill.rglob("*")):
                if file.is_file() and "__pycache__" not in file.parts:
                    target = folder / paths["skills"] / file.relative_to(SOURCE / "skills")
                    expected[target] = render(file, values)
            for name in SKILL_ASSETS.get(skill.name, []):
                target = folder / paths["skills"] / skill.name / "assets" / name
                expected[target] = render(SOURCE / name, values)
        expected[folder / paths["agent"]] = agents[tool]
    return expected


def stale_files(expected):
    """Files in the toolkit-owned skills and agents folders that source/ lacks.

    Each tool's whole skills folder and agents folder are generated, so a
    renamed or deleted skill is caught here. Everything else in the tool's
    settings folder (for example .claude/settings.local.json) is never touched.
    """
    stale = []
    for tool, paths in TOOLS.items():
        owned = [paths["skills"], str(Path(paths["agent"]).parent)]
        for folder in (ROOT / tool / sub for sub in owned):
            if folder.exists():
                stale += [p for p in sorted(folder.rglob("*")) if p.is_file()
                          and "__pycache__" not in p.parts and p not in expected]
    return stale


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true",
                        help="Report differences without writing; exit 1 on drift.")
    args = parser.parse_args()

    expected = build()
    changed = [p for p, data in expected.items()
               if not p.exists() or p.read_bytes() != data]
    stale = stale_files(expected)

    if args.check:
        for path in changed:
            print(f"out of date: {path.relative_to(ROOT)}")
        for path in stale:
            print(f"not in source: {path.relative_to(ROOT)}")
        if changed or stale:
            print("Edit source/ and run: python tools/sync.py")
            return 1
        print("Tool folders match source/.")
        return 0

    for path in changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(expected[path])
        print(f"wrote {path.relative_to(ROOT)}")
    for path in stale:
        path.unlink()
        print(f"removed {path.relative_to(ROOT)}")
        # Tidy up folders left empty, such as a renamed skill's old folder.
        parent = path.parent
        while parent != ROOT and not any(parent.iterdir()):
            parent.rmdir()
            parent = parent.parent
    if not changed and not stale:
        print("Tool folders already match source/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Small checks that keep the toolkit honest. Run: python -m unittest

1. The Claude/ and Codex/ folders match what tools/sync.py builds from source/.
2. Each Word form's tagged fields match source/form-fields.json.
3. The form filler puts each answer in the right field and keeps the file intact.
4. The generated agent files and skills are valid for the tools that load them.
5. Installing into a project uses each tool's documented paths, updates
   cleanly, and leaves other files alone; claude.ai ZIPs have the right layout.

Expected paths are written out here on purpose rather than read from the
scripts, so a wrong path in a script fails the test instead of agreeing with it.
"""

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from xml.dom import minidom
from zipfile import ZipFile

try:
    import tomllib  # Standard library from Python 3.11.
except ImportError:
    tomllib = None

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source"

# Each tool's documented layout, used to check the generated and installed files.
LAYOUTS = {
    "claude": {"repo": "Claude", "skills": ".claude/skills",
               "agent": ".claude/agents/solution-thinking-partner.md"},
    "codex": {"repo": "Codex", "skills": ".agents/skills",
              "agent": ".codex/agents/solution_thinking_partner.toml"},
}
# claude.ai rejects longer skill descriptions.
MAX_SKILL_DESCRIPTION = 200


def load(name, path):
    """Import a script by path, since tools/ and skills/ are not packages."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sync = load("sync", ROOT / "tools/sync.py")
install = load("install", ROOT / "tools/install.py")
fill_form = load("fill_form", SOURCE / "skills/form-guide/scripts/fill_form.py")
FORMS = json.loads((SOURCE / "form-fields.json").read_text(encoding="utf-8"))
SKILL_NAMES = sorted(p.name for p in (SOURCE / "skills").iterdir() if p.is_dir())


def document_xml(path):
    with ZipFile(path) as docx:
        return docx.read(fill_form.MAIN_PART)


def field_text(xml):
    """Return {field tag: its text, one line per paragraph} for a form."""
    document = minidom.parseString(xml)
    text = {}
    for key, control in fill_form.find_fields(document).items():
        content = fill_form.child(control, "sdtContent")
        lines = []
        for paragraph in content.getElementsByTagNameNS(fill_form.WORD_NS, "p"):
            runs = paragraph.getElementsByTagNameNS(fill_form.WORD_NS, "t")
            lines.append("".join(t.firstChild.data for t in runs if t.firstChild))
        text[key] = "\n".join(lines)
    return text


def front_matter(path):
    """Parse the simple YAML front matter used by agents and skills.

    Values must be valid YAML scalars: either JSON-quoted, or plain text that
    doesn't contain ": " or start with a YAML special character. Lists are
    "  - item" lines. Raises ValueError for anything a YAML loader would reject.
    """
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        raise ValueError(f"{path.name}: missing front matter")
    values, key = {}, None
    for line in text[4:].split("\n---\n", 1)[0].splitlines():
        if line.startswith("  - ") and key:
            values[key].append(line[4:])
            continue
        key, sep, value = line.partition(":")
        value = value.strip()
        if not sep or not key or key != key.strip():
            raise ValueError(f"{path.name}: bad line {line!r}")
        if value.startswith('"'):
            value = json.loads(value)
        elif ": " in value or value[:1] in set("'[]{}&*!|>%@`#,?-"):
            raise ValueError(f"{path.name}: {key} needs quoting: {value!r}")
        values[key] = value if value else []
    return values


class ToolkitTests(unittest.TestCase):

    def test_tool_folders_match_source(self):
        expected = sync.build()
        changed = [str(p.relative_to(ROOT)) for p, data in expected.items()
                   if not p.exists() or p.read_bytes() != data]
        stale = [str(p.relative_to(ROOT)) for p in sync.stale_files(expected)]
        self.assertEqual(changed + stale, [], "Run: python tools/sync.py")

    def test_form_fields_match_spec(self):
        for name, form in FORMS.items():
            with self.subTest(form=name):
                actual = fill_form.list_fields(document_xml(SOURCE / form["form"]))
                spec = {f["key"]: f["single_line"] for f in form["fields"]}
                # Same keys, same order, same single-line vs. rich-text type.
                self.assertEqual(list(actual.items()), list(spec.items()))

    def test_fill_every_field_round_trip(self):
        for name, form in FORMS.items():
            with self.subTest(form=name), tempfile.TemporaryDirectory() as tmp:
                # Distinct text per field, so a swapped field is detected.
                answers = {
                    f["key"]: f"{f['key']} text" if f["single_line"]
                    else f"{f['key']} line one\n{f['key']} line two"
                    for f in form["fields"]
                }
                source = SOURCE / form["form"]
                output = Path(tmp) / "filled.docx"
                fill_form.fill_document(source, output, answers)

                xml = document_xml(output)
                # Each field holds exactly its own answer, line for line.
                self.assertEqual(field_text(xml), answers)
                self.assertNotIn(b"showingPlcHdr", xml)
                # Styles, settings, and other parts of the .docx are kept.
                with ZipFile(source) as before, ZipFile(output) as after:
                    self.assertEqual(before.namelist(), after.namelist())

    def test_short_field_rejects_multiple_lines(self):
        xml = document_xml(SOURCE / FORMS["use_case"]["form"])
        with self.assertRaises(ValueError):
            fill_form.fill_xml(xml, {"use_case_name": "one\ntwo"})

    def test_skills_and_agents_are_valid(self):
        for tool, layout in LAYOUTS.items():
            folder = ROOT / layout["repo"]
            for name in SKILL_NAMES:
                with self.subTest(tool=tool, skill=name):
                    meta = front_matter(folder / layout["skills"] / name / "SKILL.md")
                    # Tools and claude.ai expect the name to match the folder.
                    self.assertEqual(meta["name"], name)
                    self.assertTrue(meta["description"])
                    self.assertLessEqual(len(meta["description"]), MAX_SKILL_DESCRIPTION)

        with self.subTest(agent="claude"):
            meta = front_matter(ROOT / "Claude" / LAYOUTS["claude"]["agent"])
            self.assertEqual(meta["name"], "solution-thinking-partner")
            self.assertTrue(meta["description"])
            self.assertEqual(sorted(meta["skills"]), SKILL_NAMES)

        with self.subTest(agent="codex"):
            if tomllib is None:
                self.skipTest("tomllib needs Python 3.11 or later")
            path = ROOT / "Codex" / LAYOUTS["codex"]["agent"]
            agent = tomllib.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(agent["name"], "solution_thinking_partner")
            self.assertTrue(agent["description"])
            for name in SKILL_NAMES:
                self.assertIn(name, agent["developer_instructions"])

    def test_install_into_project(self):
        for tool, layout in LAYOUTS.items():
            with self.subTest(tool=tool), tempfile.TemporaryDirectory() as tmp:
                project = Path(tmp)
                skills = project / layout["skills"]
                own_skill = skills / "my-own-skill/SKILL.md"
                own_skill.parent.mkdir(parents=True)
                own_skill.write_text("keep", encoding="utf-8")

                install.install(tool, project)
                # A file the toolkit no longer ships must vanish on update.
                leftover = skills / "form-guide/old-file.txt"
                leftover.write_text("stale", encoding="utf-8")
                install.install(tool, project)

                for name in SKILL_NAMES:
                    installed = skills / name / "SKILL.md"
                    shipped = ROOT / layout["repo"] / layout["skills"] / name / "SKILL.md"
                    self.assertEqual(installed.read_bytes(), shipped.read_bytes())
                self.assertTrue((skills / "form-guide/assets/Use Case Form.docx").is_file())
                self.assertTrue((skills / "form-guide/scripts/fill_form.py").is_file())
                self.assertTrue((project / layout["agent"]).is_file())
                self.assertFalse(leftover.exists())
                self.assertEqual(own_skill.read_text(encoding="utf-8"), "keep")

    def test_claude_ai_bundle(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            install.build_claude_ai(output)
            for name in SKILL_NAMES:
                with self.subTest(skill=name), ZipFile(output / f"{name}.zip") as bundle:
                    # claude.ai wants the skill folder at the root of the ZIP.
                    entries = bundle.namelist()
                    self.assertIn(f"{name}/SKILL.md", entries)
                    self.assertTrue(all(e.startswith(f"{name}/") for e in entries))
            instructions = (output / "Project instructions.md").read_text(encoding="utf-8")
            self.assertFalse(instructions.startswith("---"))
            self.assertIn("Capture the workflow", instructions)


if __name__ == "__main__":
    unittest.main()

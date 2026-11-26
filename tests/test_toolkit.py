"""Three small checks that keep the toolkit honest. Run: python -m unittest

1. The Claude/ and Codex/ folders match what tools/sync.py builds from source/.
2. Each Word form's tagged fields match source/form-fields.json.
3. The form filler can fill every field of each form and the result reopens.
"""

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source"


def load(name, path):
    """Import a script by path, since tools/ and skills/ are not packages."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sync = load("sync", ROOT / "tools/sync.py")
fill_form = load("fill_form", SOURCE / "skills/use-case-guide/scripts/fill_form.py")
FORMS = json.loads((SOURCE / "form-fields.json").read_text(encoding="utf-8"))


def document_xml(path):
    with ZipFile(path) as docx:
        return docx.read(fill_form.MAIN_PART)


class ToolkitTests(unittest.TestCase):

    def test_tool_folders_match_source(self):
        expected, skill_names = sync.build()
        changed = [str(p.relative_to(ROOT)) for p, data in expected.items()
                   if not p.exists() or p.read_bytes() != data]
        stale = [str(p.relative_to(ROOT)) for p in sync.stale_files(expected, skill_names)]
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
                answers = {
                    f["key"]: f"{f['key']} text" if f["single_line"]
                    else f"{f['key']} line one\n{f['key']} line two"
                    for f in form["fields"]
                }
                output = Path(tmp) / "filled.docx"
                fill_form.fill_document(SOURCE / form["form"], output, answers)

                xml = document_xml(output).decode("utf-8")
                for text in answers.values():
                    for line in text.splitlines():
                        self.assertIn(line, xml)
                # Every field is filled, so no placeholder flags remain, and
                # the filled copy still exposes the same fields.
                self.assertNotIn("showingPlcHdr", xml)
                self.assertEqual(list(fill_form.list_fields(xml.encode("utf-8"))),
                                 [f["key"] for f in form["fields"]])

    def test_short_field_rejects_multiple_lines(self):
        xml = document_xml(SOURCE / FORMS["use_case"]["form"])
        with self.assertRaises(ValueError):
            fill_form.fill_xml(xml, {"use_case_name": "one\ntwo"})


if __name__ == "__main__":
    unittest.main()

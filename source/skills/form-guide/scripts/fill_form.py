"""Fill a toolkit Word form's tagged fields and write a separate editable copy.

Works with any toolkit form (Use Case Form, Adoption and Training Plan, Value
Realization Scorecard). The fields are read from the form itself: each fillable
field is a Word content control with a tag, and the JSON answers are keyed by
those tags. Plain-text controls accept a single line; rich-text controls accept
several paragraphs.
"""

import argparse
import io
import json
from pathlib import Path
from xml.dom import minidom
from zipfile import ZipFile

# WordprocessingML namespaces and the part of the .docx that holds the body.
WORD_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML_NS = "http://www.w3.org/XML/1998/namespace"
MAIN_PART = "word/document.xml"


def child(parent, name):
    """Return the first direct Word-namespace child element called `name`."""
    return next(
        (node for node in parent.childNodes
         if node.namespaceURI == WORD_NS and node.localName == name),
        None,
    )


def find_fields(document):
    """Map each content-control tag in the document to its <w:sdt> element."""
    fields = {}
    for control in document.getElementsByTagNameNS(WORD_NS, "sdt"):
        properties = child(control, "sdtPr")
        tag = child(properties, "tag") if properties is not None else None
        key = tag.getAttributeNS(WORD_NS, "val") if tag is not None else ""
        if not key:
            continue  # Untagged controls are not part of the form contract.
        if key in fields:
            raise ValueError(f"Duplicate form field: {key}")
        fields[key] = control
    return fields


def is_single_line(control):
    """A plain-text control (<w:text/>) holds one line; rich text holds many."""
    return child(child(control, "sdtPr"), "text") is not None


def list_fields(xml):
    """Return {tag: single_line} for a form's document.xml, in document order."""
    fields = find_fields(minidom.parseString(xml))
    return {key: is_single_line(control) for key, control in fields.items()}


def fill_xml(xml, answers):
    """Replace each answered field's content with the answer text."""
    document = minidom.parseString(xml)
    fields = find_fields(document)

    # Validate every answer against what the form actually contains.
    unknown = sorted(answers.keys() - fields.keys())
    if unknown:
        raise ValueError(
            f"Unknown field(s) {', '.join(unknown)}. "
            f"This form has: {', '.join(fields)}."
        )
    for key, value in answers.items():
        if is_single_line(fields[key]) and len(value.splitlines()) != 1:
            raise ValueError(f"Use a single line for {key}.")

    for key, value in answers.items():
        control = fields[key]
        properties = child(control, "sdtPr")
        content = child(control, "sdtContent")
        first = child(content, "p") if content is not None else None
        if first is None:
            raise ValueError(f"Expected a paragraph in form field: {key}")

        # Keep the field's paragraph style so filled text looks like the form.
        style = child(first, "pPr")

        # Drop the "showing placeholder" flag so Word treats this as real text.
        placeholder = child(properties, "showingPlcHdr")
        if placeholder is not None:
            properties.removeChild(placeholder)
        for node in list(content.childNodes):
            content.removeChild(node)

        # One Word paragraph per line of the answer.
        for line in value.splitlines():
            paragraph = document.createElementNS(WORD_NS, "w:p")
            if style is not None:
                paragraph.appendChild(style.cloneNode(deep=True))
            run = document.createElementNS(WORD_NS, "w:r")
            text = document.createElementNS(WORD_NS, "w:t")
            text.setAttributeNS(XML_NS, "xml:space", "preserve")
            text.appendChild(document.createTextNode(line))
            run.appendChild(text)
            paragraph.appendChild(run)
            content.appendChild(paragraph)

    return document.toxml(encoding="utf-8")


def fill_document(source, output, answers):
    """Write `output` as a copy of `source` with `answers` filled in."""
    if source.suffix.lower() != ".docx" or output.suffix.lower() != ".docx":
        raise ValueError("Input and output must be .docx files.")
    if not isinstance(answers, dict) or not answers:
        raise ValueError("Supply a nonempty JSON object keyed by form field.")
    for key, value in answers.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Supply nonempty text for {key} or omit the field.")

    # Rebuild the zip in memory, swapping only the main document part.
    buffer = io.BytesIO()
    with ZipFile(source) as original, ZipFile(buffer, "w") as updated:
        document = fill_xml(original.read(MAIN_PART), answers)
        for entry in original.infolist():
            contents = document if entry.filename == MAIN_PART else original.read(entry)
            updated.writestr(entry, contents)

    # "x" mode refuses to overwrite, so a blank or existing form is never lost.
    with output.open("xb") as file:
        file.write(buffer.getbuffer())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Blank form or existing copy")
    parser.add_argument("answers", type=Path, help="UTF-8 JSON of field text")
    parser.add_argument("output", type=Path, help="New .docx path to write")
    args = parser.parse_args()
    try:
        # utf-8-sig tolerates a byte-order mark from Windows editors.
        answers = json.loads(args.answers.read_text(encoding="utf-8-sig"))
        fill_document(args.source, args.output, answers)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(args.output)


if __name__ == "__main__":
    main()

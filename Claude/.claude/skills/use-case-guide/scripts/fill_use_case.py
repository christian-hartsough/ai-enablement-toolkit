"""Fill the toolkit's tagged Word form and write a separate editable copy."""

import argparse
import io
import json
from pathlib import Path
from xml.dom import minidom
from zipfile import ZipFile

WORD_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML_NS = "http://www.w3.org/XML/1998/namespace"
MAIN_PART = "word/document.xml"
SHORT_FIELDS = {"use_case_name", "workflow_owner"}
FIELDS = SHORT_FIELDS | {"problem", "solution", "success", "next_step"}


def child(parent, name):
    return next(
        (node for node in parent.childNodes
         if node.namespaceURI == WORD_NS and node.localName == name),
        None,
    )


def fill_xml(xml, answers):
    document = minidom.parseString(xml)
    fields = {}
    for control in document.getElementsByTagNameNS(WORD_NS, "sdt"):
        properties = child(control, "sdtPr")
        tag = child(properties, "tag") if properties is not None else None
        if tag is not None and tag.getAttributeNS(WORD_NS, "val") in FIELDS:
            key = tag.getAttributeNS(WORD_NS, "val")
            if key in fields:
                raise ValueError(f"Duplicate form field: {key}")
            fields[key] = control
    if fields.keys() != FIELDS:
        raise ValueError("Input must contain all six tagged Use Case Form fields.")

    for key, value in answers.items():
        control = fields[key]
        properties = child(control, "sdtPr")
        content = child(control, "sdtContent")
        first = child(content, "p") if content is not None else None
        if first is None:
            raise ValueError(f"Expected a paragraph in form field: {key}")
        style = child(first, "pPr")
        placeholder = child(properties, "showingPlcHdr")
        if placeholder is not None:
            properties.removeChild(placeholder)
        for node in list(content.childNodes):
            content.removeChild(node)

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
    if source.suffix.lower() != ".docx" or output.suffix.lower() != ".docx":
        raise ValueError("Input and output must be .docx files.")
    if not isinstance(answers, dict) or not answers or answers.keys() - FIELDS:
        raise ValueError("Supply a nonempty JSON object using the documented form field keys.")
    for key, value in answers.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Supply nonempty text for {key} or omit the field.")
        if key in SHORT_FIELDS and len(value.splitlines()) != 1:
            raise ValueError(f"Use a single line for {key}.")

    buffer = io.BytesIO()
    with ZipFile(source) as original, ZipFile(buffer, "w") as updated:
        document = fill_xml(original.read(MAIN_PART), answers)
        for entry in original.infolist():
            contents = document if entry.filename == MAIN_PART else original.read(entry)
            updated.writestr(entry, contents)
    with output.open("xb") as file:
        file.write(buffer.getbuffer())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("answers", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        answers = json.loads(args.answers.read_text(encoding="utf-8-sig"))
        fill_document(args.source, args.output, answers)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(args.output)


if __name__ == "__main__":
    main()

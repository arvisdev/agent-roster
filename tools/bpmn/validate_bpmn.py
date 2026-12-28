#!/usr/bin/env python3
"""Validate a BPMN 2.0 XML file against the official BPMN 2.0 schema set.

Usage:  python3 validate_bpmn.py <file.bpmn.xml>

Exit codes: 0 = valid, 1 = invalid (schema or parse error), 2 = usage error.
Warns (exit stays 0) when the file parses but contains no BPMN namespace
elements — likely a misnamed file.
"""
import os
import sys

try:
    from lxml import etree
except ImportError:  # degrade gracefully; do not assume pip is available
    sys.stderr.write(
        "error: the 'lxml' package is required for BPMN validation "
        f"(no usable etree backend). Install it with your system package "
        f"manager (e.g. apt install python3-lxml or {os.path.basename(sys.executable)} -m pip install lxml).\n"
    )
    sys.exit(2)

BPMN_NS = "http://www.omg.org/spec/BPMN/20100524/MODEL"
SCHEMA_DIR = os.path.dirname(os.path.abspath(__file__))
BPMN20_XSD = os.path.join(SCHEMA_DIR, "BPMN20.xsd")


def main(argv):
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        sys.stderr.write(f"usage: {os.path.basename(argv[0])} <file.bpmn.xml>\n")
        return 2

    path = argv[1]
    if not os.path.isfile(path):
        sys.stderr.write(f"error: file not found: {path}\n")
        return 2

    try:
        schema = etree.XMLSchema(etree.parse(BPMN20_XSD))
    except (etree.XMLSyntaxError, OSError) as exc:
        sys.stderr.write(f"error: cannot load BPMN schema from {BPMN20_XSD}: {exc}\n")
        return 2

    try:
        doc = etree.parse(path)
    except etree.XMLSyntaxError as exc:
        sys.stderr.write(f"INVALID: XML parse error in {path}\n")
        sys.stderr.write(f"  line {exc.lineno}, column {exc.position}: {exc.msg}\n")
        return 1

    root = doc.getroot()
    has_bpmn = any(
        elem.tag.startswith("{" + BPMN_NS + "}")
        for elem in root.iter()
    ) or root.tag.startswith("{" + BPMN_NS + "}")
    if not has_bpmn:
        print(
            "WARNING: file parses but contains no elements in the BPMN 2.0 "
            f"namespace ({BPMN_NS}) — wrong file or wrong root namespace? "
            "Treating as valid against the schema (exit 0).",
            file=sys.stderr,
        )

    if schema.validate(doc):
        print(f"VALID: {path} conforms to BPMN 2.0 schema.")
        return 0

    print(f"INVALID: {path} does not conform to BPMN 2.0 schema:")
    for err in schema.error_log:
        # lxml error lines look like: <file>:<line>:<col>,<level>: <message>
        print(f"  line {err.line}, column {err.column}: {err.message} (element context: {err.domain_name}/{err.type_name})")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))

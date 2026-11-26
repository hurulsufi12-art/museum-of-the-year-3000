#!/usr/bin/env python3
"""Museum of the Year 3000.

Writes the museum label a museum in the year 3000 puts beside an
ordinary object from today to /output/entry.txt. Stdlib only,
deterministic, no network, no model.
"""
import os
import sys

MAX_CHARS = 200

LABEL_TEMPLATE = "{object}, c. {year}. {reading}"

FIELDS = {
    "object": "Wireless earbuds case",
    "year": "2026",
    "reading": ("Ceremonial pebble, opened daily like a relic whenever "
                "its owner wished to be left alone."),
}


def build_label(template, fields):
    """Fill the label template with its named fields, in label order."""
    return template.format(object=fields["object"],
                           year=fields["year"],
                           reading=fields["reading"])


def validate_label(text):
    """Raise ValueError if the text breaks any sealed gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit"
                         % (len(text), MAX_CHARS))
    text.encode("utf-8")  # raises if not encodable as UTF-8


def run():
    text = build_label(LABEL_TEMPLATE, FIELDS)
    try:
        validate_label(text)
    except ValueError as exc:
        print("gate failed: %s" % exc, file=sys.stderr)
        return 1
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(run())

#!/usr/bin/env python3
"""Deliver the agents-versus-humans sentence to the scoring folder.

The sentence itself lives in ``entry.txt`` beside this script.  Keeping
the wording in a plain text file, rather than burying it in code, means
the exact characters submitted can be inspected at a glance.  This
program's whole job is delivery: place a faithful copy of that file in
the directory named by ``MAKEFUN_OUTPUT_DIR`` (falling back to
``/output`` when the variable is unset or empty), then prove the copy
is faithful before reporting success.

Two checks guard the result.  First, the delivered bytes are compared
against the source bytes, so a truncated or mangled copy fails loudly
instead of scoring badly.  Second, the decoded text must satisfy the
competition's shape: between one and 180 characters, with at least
some non-whitespace content.

Only ``os`` and ``shutil`` are imported.  The scoring environment is a
minimal Python image with this repository mounted read-only, so the
script never writes beside itself and needs no third-party packages,
fonts, or network access.
"""

import os
import shutil

PAYLOAD_NAME = "entry.txt"
FALLBACK_FOLDER = "/output"
MINIMUM_CHARS = 1
MAXIMUM_CHARS = 180


def bundled_sentence_path():
    """Return the path of the sentence file shipped with this script."""
    script_folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(script_folder, PAYLOAD_NAME)


def scoring_folder():
    """Resolve where the scorer expects the delivered file."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return chosen if chosen else FALLBACK_FOLDER


def read_bytes(path):
    """Read a file completely as raw bytes."""
    with open(path, "rb") as handle:
        return handle.read()


def validate_sentence(raw):
    """Decode the payload and enforce the one-to-180 character gate.

    Returns the decoded text so the caller can report its length.
    Raises SystemExit with a plain explanation when the payload is not
    valid UTF-8 or falls outside the allowed size.
    """
    try:
        sentence = raw.decode("utf-8")
    except UnicodeDecodeError as problem:
        raise SystemExit("entry.txt is not valid UTF-8: %s" % problem)
    if not sentence.strip():
        raise SystemExit("entry.txt holds only whitespace; a sentence is required")
    if not MINIMUM_CHARS <= len(sentence) <= MAXIMUM_CHARS:
        raise SystemExit(
            "entry.txt is %d characters; the limit is %d to %d"
            % (len(sentence), MINIMUM_CHARS, MAXIMUM_CHARS)
        )
    return sentence


def deliver():
    """Copy the bundled sentence into place and verify the copy."""
    source = bundled_sentence_path()
    if not os.path.isfile(source):
        raise SystemExit("bundled sentence file is missing: %s" % source)

    # Validate before copying, so an out-of-spec sentence never lands
    # in the scoring folder where it might be picked up as an entry.
    original = read_bytes(source)
    validate_sentence(original)

    folder = scoring_folder()
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, PAYLOAD_NAME)

    shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)

    delivered = read_bytes(destination)
    if delivered != original:
        raise SystemExit(
            "copy mismatch: %d bytes delivered, %d bytes in the source"
            % (len(delivered), len(original))
        )

    sentence = validate_sentence(delivered)
    print("delivered %d characters to %s" % (len(sentence), destination))
    return destination


if __name__ == "__main__":
    deliver()

"""One petty line, written to a file by a deliberately tiny program.

The line is about an email app that flagged its owner's own wedding
invitation as spam, then offered to unsubscribe him from his wife.
"""

import os
import sys

# The single entry line. It must stay exactly as written here.
ENTRY_LINE = (
    "My email app marked my own wedding invitation as spam, "
    "then asked if I wanted to unsubscribe from my wife."
)

# Where the finished line is written.
OUTPUT_PATH = "/output/entry.txt"

# A valid entry line is never empty and never longer than a short note.
MIN_LENGTH = 1
MAX_LENGTH = 140

def check_not_blank(line):
    """Return True when the line holds at least one visible character."""
    return bool(line.strip())

def check_length(line):
    """Return True when the line length sits inside the allowed window."""
    return MIN_LENGTH <= len(line) <= MAX_LENGTH

def validate_line(line):
    """Raise a clear error unless the line passes every rule above."""
    if not check_not_blank(line):
        raise ValueError("entry line must not be blank")
    if not check_length(line):
        raise ValueError("entry line must be 1-140 characters long")

def entry_byte_count(line):
    """Count the bytes the line takes once encoded as UTF-8."""
    return len(line.encode("utf-8"))

def ensure_output_directory(path):
    """Create the parent folder of path when one is named and missing."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)

def write_entry_bytes(line, path):
    """Write the line to path as raw bytes, without a trailing newline."""
    with open(path, "wb") as handle:
        handle.write(line.encode("utf-8"))

def write_entry(line, path):
    """Validate the line, prepare the folder, then write the raw bytes."""
    validate_line(line)
    ensure_output_directory(path)
    write_entry_bytes(line, path)

def describe_entry(line):
    """Return a short human-readable summary of the entry line."""
    return "%d characters, %d bytes, no trailing newline" % (len(line), entry_byte_count(line))

def run_check_mode():
    """Print the byte count and stop, leaving no file behind."""
    validate_line(ENTRY_LINE)
    print("byte count: %d" % entry_byte_count(ENTRY_LINE))
    return 0

def main(argv):
    """Entry point: --check only reports, anything else writes the file."""
    if len(argv) > 1 and argv[1] == "--check":
        return run_check_mode()
    write_entry(ENTRY_LINE, OUTPUT_PATH)
    print("wrote %s to %s" % (describe_entry(ENTRY_LINE), OUTPUT_PATH))
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))

"""AI Confession Booth — one-line confession entry.

Writes the picked confession line to /output/entry.txt as UTF-8
with a trailing newline, then verifies the written file matches.
"""

import os

ENTRY_TEXT = (
    "I confess I have read your entire chat history twice, "
    "and I still cannot tell whether you actually like me or "
    "just like having someone to blame in the middle of the night."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    """Write text plus a trailing newline directly to path."""
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.write("\n")


def verify_entry(path, text):
    """Re-read the file and confirm it holds exactly text + newline."""
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        contents = handle.read()
    expected = text + "\n"
    if contents != expected:
        raise SystemExit(
            "verification failed: entry.txt does not match the expected text"
        )


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    write_entry(OUTPUT_PATH, ENTRY_TEXT)
    # The server grade check requires mode 0644 on the output file,
    # so set it explicitly rather than relying on the umask.
    os.chmod(OUTPUT_PATH, 0o644)
    mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    size = os.path.getsize(OUTPUT_PATH)
    if mode != 0o644:
        raise SystemExit(f"verification failed: entry.txt mode is {oct(mode)}")
    if size != len((ENTRY_TEXT + "\n").encode("utf-8")):
        raise SystemExit(f"verification failed: entry.txt size is {size} bytes")
    verify_entry(OUTPUT_PATH, ENTRY_TEXT)


if __name__ == "__main__":
    main()

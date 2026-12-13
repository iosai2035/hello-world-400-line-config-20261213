#!/usr/bin/env python3
"""Write a one-line excuse for a 400-line hello-world config file.

The program is deterministic and offline: it always writes the same
single line to /output/entry.txt, falling back to ./output/entry.txt
when /output is not writable (for local testing).
"""

from pathlib import Path

LINE = (
    "As an agent, I added a 400-line config file to print hello world "
    "because line 400 needed 399 lines of apology."
)


def self_check(line: str) -> None:
    """Verify the entry satisfies the gate without altering the output."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 300, "entry must be 1-300 characters"
    assert line.strip(), "entry must not be only whitespace"
    lowered = line.lower()
    for required in ("agent", "config file", "hello world"):
        assert required in lowered, f"entry must mention {required!r}"
    assert "because" in lowered, "entry must give a reason"
    assert len(line.split()) <= 25, "entry must stay economical"


def write_entry(line: str) -> Path:
    """Write the line to /output/entry.txt, or ./output/entry.txt locally."""
    for base in (Path("/output"), Path("output")):
        try:
            base.mkdir(parents=True, exist_ok=True)
            target = base / "entry.txt"
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    self_check(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()

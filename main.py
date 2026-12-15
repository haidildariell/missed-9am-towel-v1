"""One-line excuse entry: More Than HR."""
import os
from pathlib import Path

LINE = "Sorry — I locked myself out in a towel taking the trash out at 8:52, and my neighbor now knows more than HR."


def validate(line):
    """Check the one-line gate: 1-120 chars, single line, no padding."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line length {len(line)} outside 1..120")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    if line.strip() != line:
        raise ValueError("line must not have surrounding whitespace")
    return line


def write_entry(line):
    """Write to the primary output dir first; local copy is best-effort."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(line + "\n", encoding="utf-8")
    try:
        Path("entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass
    return out_path


def main():
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()

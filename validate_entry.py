"""Validate the strangest gift tag entry: one line, at most 120 characters."""

from pathlib import Path


def load_entry(path="entry.txt"):
    text = Path(path).read_text(encoding="utf-8").strip()
    if not text:
        raise ValueError("entry is empty")
    return text


def check_entry(text):
    checks = {
        "one_line": "\n" not in text,
        "within_120": len(text) <= 120,
        "not_too_short": len(text) >= 20,
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise ValueError(f"failed: {', '.join(failed)}")
    return checks


def summarise(text):
    return {"words": len(text.split()), "characters": len(text)}


if __name__ == "__main__":
    entry = load_entry()
    print("gift tag ok:", check_entry(entry), summarise(entry))

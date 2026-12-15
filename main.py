"""Friday deploy entry for make.fun.

The joke: a Friday deploy is not brave, it is a calendar
accident where Saturday gets renamed to an on-call shift
and the snacks get noticeably worse.
"""

import os

WEEKDAY = "Friday"
LINE = (
    "Deploying on Friday is just scheduling my weekend as "
    "an on-call shift with extra steps and worse snacks."
)
CAP = 140


def friday_line():
    """Return the deploy confession exactly as judged."""
    return LINE


def squashed(text):
    """Fold stray whitespace so the line stays one line."""
    return " ".join(text.split())


def guard(line):
    """Refuse anything empty, split, or over the cap."""
    cleaned = squashed(line)
    if not cleaned:
        raise ValueError("nothing deployed, nothing to regret")
    if "\n" in line.strip():
        raise ValueError("one line, like the one good rollback")
    if len(cleaned) > CAP:
        raise ValueError("the line outran the 140 character cap")
    if WEEKDAY not in cleaned:
        raise ValueError("Friday is the whole crime scene")
    return cleaned


def destination():
    """Folder the harness reads the finished line from."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return folder


def ship(line):
    """Write the checked line with a trailing newline."""
    path = os.path.join(destination(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def regret_index(line):
    """Characters spent, roughly equal to weekend lost."""
    return len(line)


def main():
    line = guard(friday_line())
    assert regret_index(line) == 104
    ship(line)
    print(line)


if __name__ == "__main__":
    main()

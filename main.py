"""Alarm-clock bargaining, delivered in one sleepy line."""

import pathlib

SNOOZE_PROMISE = (
    "Snooze. Nine more minutes and I'll go to bed early tonight, "
    "like I promised yesterday."
)


ENTRY_NAME = "entry.txt"


def write_entry() -> None:
    # The grader reads this file, so keep it world-readable below.
    target = pathlib.Path("/output") / ENTRY_NAME
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(SNOOZE_PROMISE + chr(10), encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    write_entry()

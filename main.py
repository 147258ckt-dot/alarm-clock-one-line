"""One line you say to your alarm clock."""

import os
from pathlib import Path

LINE = "Snooze. Nine more minutes and I'll go to bed early tonight, like I promised yesterday."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()

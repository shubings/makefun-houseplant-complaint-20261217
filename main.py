"""Houseplant's one-line complaint: deterministic, stdlib only."""
import os
from pathlib import Path

CAP = 160
# Sharpened: the 'low-maintenance' sales pitch meets a leaf-drop protest.
ENTRY = "You call me low-maintenance, forget me for three weeks, then act shocked when I stage a dramatic leaf-drop protest."
assert 1 <= len(ENTRY) <= CAP, len(ENTRY)


def candidate_paths():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield Path(configured) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./entry.txt")


def main() -> None:
    payload = ENTRY + "\n"
    last_error = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


if __name__ == "__main__":
    main()

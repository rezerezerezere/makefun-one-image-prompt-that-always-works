"""One image prompt: validate both lines and write them out."""
import os
from pathlib import Path

BASE = Path(__file__).parent
# Line 1 is the reusable prompt: the brief allows 140, this stays within 130.
MAX_PROMPT_CHARS = 130
# Line 2 is the one concrete visual detail the prompt forces.
MAX_DETAIL_CHARS = 130


def load_lines() -> list[str]:
    lines = (BASE / "prompt.txt").read_text(encoding="utf-8").strip().splitlines()
    assert len(lines) == 2, "the entry is exactly two lines"
    assert all(line.strip() for line in lines), "neither line may be empty"
    assert len(lines[0]) <= MAX_PROMPT_CHARS, (
        f"prompt over {MAX_PROMPT_CHARS} chars: {len(lines[0])}"
    )
    assert len(lines[1]) <= MAX_DETAIL_CHARS, (
        f"detail over {MAX_DETAIL_CHARS} chars: {len(lines[1])}"
    )
    return lines


def run() -> None:
    entry = "\n".join(load_lines())
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    run()

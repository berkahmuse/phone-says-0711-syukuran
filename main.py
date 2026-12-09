import os
from pathlib import Path

ENTRY = "As your unpaid therapist, I've seen the 3 a.m. searches, deleted drafts, and ex-profile visits; shall I switch to dark mode so we can both pretend this is healing?"

def main():
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY and "\r" not in ENTRY
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()

import os
from pathlib import Path


ENTRY_TEXT = """GOOD GIRL-INSPIRED — MACERATION DIARY (100 g)
Almond accord (not bitter-almond oil) 1.0 g; coffee CO2 1.8 g; tuberose absolute 3.0 g; jasmine sambac absolute 2.6 g; tonka absolute 2.2 g; cacao absolute 1.4 g; vanilla oleoresin 4.0 g; perfumer's alcohol 84.0 g.
Day 0: warm tonka, cacao and vanilla in alcohol in a water bath off the heat; cool. Stir in tuberose and jasmine, then coffee, almond last. Seal in amber glass.
Days 1-7: shake daily. Days 8-28: rest dark and cool, shake weekly. Cure 4 weeks total; longer if alcohol bite remains.
Safety: patch-test one diluted spray inside elbow, wait 24 hours; do not wear if red or itchy. Never apply undiluted; keep from eyes, broken skin, flames and children."""


MAX_ENTRY_CHARS = 1000


def validate_entry_text(text: str) -> str:
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > MAX_ENTRY_CHARS:
        raise ValueError(f"entry text is {len(text)} chars; limit is {MAX_ENTRY_CHARS}")
    return text


def entry_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    text = validate_entry_text(ENTRY_TEXT)
    with entry_path().open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()


from pathlib import Path
import re

CLEANED_DIR = Path("cleaned_text")

# Approximate English token count:
# This is only a planning estimate, not the model's exact tokenizer.
def estimate_tokens(text):
    return len(text) / 3.5


for pair_dir in sorted(CLEANED_DIR.iterdir()):

    if not pair_dir.is_dir():
        continue

    print(f"\n{'=' * 65}")
    print(f"PAIR: {pair_dir.name}")
    print("=" * 65)

    for paper_path in sorted(pair_dir.glob("*.txt")):

        text = paper_path.read_text(encoding="utf-8")

        # Extract likely section headings
        headings = []

        for line in text.splitlines():
            line = line.strip()

            if not line or len(line) > 120:
                continue

            if re.match(
                r"^(\d+(\.\d+)*\.?\s+|abstract$|introduction$|"
                r"conclusion(s)?$|discussion$|references$|"
                r"method(s|ology)?$|results$)",
                line,
                re.IGNORECASE
            ):
                headings.append(line)

        print(f"\nPaper: {paper_path.name}")
        print(f"Characters: {len(text):,}")
        print(f"Estimated tokens: {estimate_tokens(text):,.0f}")
        print("Possible section headings:")

        for heading in headings[:30]:
            print(f"  - {heading}")

        if len(headings) > 30:
            print(f"  ... and {len(headings) - 30} more")

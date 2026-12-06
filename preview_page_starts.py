
from pathlib import Path
import re

CLEANED_DIR = Path("cleaned_text")

for pair_dir in sorted(CLEANED_DIR.iterdir()):
    if not pair_dir.is_dir():
        continue

    print("\n" + "=" * 70)
    print(f"PAIR: {pair_dir.name}")
    print("=" * 70)

    for paper_path in sorted(pair_dir.glob("*.txt")):
        text = paper_path.read_text(encoding="utf-8")

        # Small papers can be processed in full, so skip page preview.
        if len(text) < 12000:
            continue

        pages = re.split(r"--- PAGE \d+ ---", text)

        print(f"\nPAPER: {paper_path.name}")

        for page_number, page in enumerate(pages, start=1):
            lines = [
                line.strip()
                for line in page.splitlines()
                if line.strip()
            ]

            if lines:
                print(
                    f"Page {page_number}: "
                    + " | ".join(lines[:2])[:220]
                )

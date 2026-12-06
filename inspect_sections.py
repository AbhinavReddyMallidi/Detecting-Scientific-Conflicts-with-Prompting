
from pathlib import Path
import re

CLEANED_DIR = Path("cleaned_text")

SECTION_PATTERN = re.compile(
    r"^(abstract|introduction|background|related work|"
    r"materials and methods|methods|methodology|"
    r"experimental setup|experiments|results|"
    r"discussion|conclusion|conclusions|"
    r"limitations|references)$",
    re.IGNORECASE
)

for pair_dir in sorted(CLEANED_DIR.iterdir()):
    if not pair_dir.is_dir():
        continue

    print(f"\n{'=' * 70}")
    print(f"PAIR: {pair_dir.name}")
    print("=" * 70)

    for paper_path in sorted(pair_dir.glob("*.txt")):
        text = paper_path.read_text(encoding="utf-8")
        current_page = "Unknown"

        print(f"\nPAPER: {paper_path.name}")

        for line in text.splitlines():
            line = line.strip()

            page_match = re.match(r"--- PAGE (\d+) ---", line)
            if page_match:
                current_page = page_match.group(1)
                continue

            if not line or len(line) > 100:
                continue

            if SECTION_PATTERN.match(line):
                print(f"  Page {current_page}: {line}")

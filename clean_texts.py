
from pathlib import Path
from ftfy import fix_text

SOURCE_DIR = Path("extracted_text")
OUTPUT_DIR = Path("cleaned_text")

OUTPUT_DIR.mkdir(exist_ok=True)

processed = 0

for pair_dir in sorted(SOURCE_DIR.iterdir()):

    if not pair_dir.is_dir():
        continue

    output_pair_dir = OUTPUT_DIR / pair_dir.name
    output_pair_dir.mkdir(parents=True, exist_ok=True)

    for text_file in sorted(pair_dir.glob("*.txt")):

        original_text = text_file.read_text(encoding="utf-8")

        cleaned_text = fix_text(original_text)

        output_file = output_pair_dir / text_file.name

        output_file.write_text(
            cleaned_text,
            encoding="utf-8"
        )

        processed += 1

        print(f"Cleaned: {text_file.name}")
        print(f"Saved: {output_file}")

print("\n------------------------------")
print(f"Completed: {processed} papers cleaned")
print("------------------------------")


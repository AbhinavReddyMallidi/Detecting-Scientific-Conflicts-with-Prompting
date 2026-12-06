
from pathlib import Path
import json
import pymupdf

# Project folders
PAPERS_DIR = Path("papers")
OUTPUT_DIR = Path("extracted_text")

# Create output folder if it does not exist
OUTPUT_DIR.mkdir(exist_ok=True)

summary = []

# Process each paper pair
for pair_dir in sorted(PAPERS_DIR.iterdir()):

    if not pair_dir.is_dir():
        continue

    pair_output_dir = OUTPUT_DIR / pair_dir.name
    pair_output_dir.mkdir(parents=True, exist_ok=True)

    print(f"\nProcessing {pair_dir.name}...")

    pdf_files = sorted(pair_dir.glob("*.pdf"))

    if not pdf_files:
        print("  WARNING: No PDF files found.")
        continue

    for pdf_path in pdf_files:

        try:
            document = pymupdf.open(pdf_path)
            extracted_pages = []

            # Extract text page by page
            for page_number, page in enumerate(document, start=1):
                page_text = page.get_text("text")

                extracted_pages.append(
                    f"\n\n--- PAGE {page_number} ---\n\n{page_text}"
                )

            full_text = "".join(extracted_pages)

            # Save extracted text using the original PDF filename
            output_path = pair_output_dir / f"{pdf_path.stem}.txt"
            output_path.write_text(
                full_text,
                encoding="utf-8"
            )

            page_count = len(document)
            character_count = len(full_text)

            summary.append({
                "pair_id": pair_dir.name,
                "pdf_filename": pdf_path.name,
                "text_filename": output_path.name,
                "pages": page_count,
                "characters": character_count
            })

            print(f"  PDF: {pdf_path.name}")
            print(f"  Pages: {page_count}")
            print(f"  Extracted characters: {character_count}")
            print(f"  Saved: {output_path}")

            if character_count < 1000:
                print("  WARNING: Very little text extracted. Check this PDF.")

            document.close()

        except Exception as error:
            print(f"  ERROR processing {pdf_path.name}: {error}")

# Save extraction summary
summary_path = OUTPUT_DIR / "extraction_summary.json"

summary_path.write_text(
    json.dumps(summary, indent=4, ensure_ascii=False),
    encoding="utf-8"
)

print("\n--------------------------------")
print("PDF EXTRACTION COMPLETED")
print("--------------------------------")
print(f"Total PDFs processed: {len(summary)}")
print(f"Summary saved to: {summary_path}")


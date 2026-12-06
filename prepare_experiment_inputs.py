
from pathlib import Path
import re

CLEANED_DIR = Path("cleaned_text")
OUTPUT_DIR = Path("experiment_inputs")

# Each entry identifies the source filename and PDF pages to include.
PAPER_SELECTIONS = {
    "pair1": {
        "paper_a": {
            "filename": "Do We Need Hundreds of Classifiers to Solve Real World Classification Problems set 3 paper 3.txt",
            "pages": [(1, 3), (6, 9), (24, 29), (32, 45)],
            "title": "Do We Need Hundreds of Classifiers to Solve Real World Classification Problems (2014)"
        },
        "paper_b": {
            "filename": "Are Random Forests Truly the Best Classifiers set 3 paper 3.txt",
            "pages": [(1, 6)],
            "title": "Are Random Forests Truly the Best Classifiers (2016)"
        }
    },

    "pair2": {
        "paper_a": {
            "filename": "Comparing Random Forest with Logistic Regression set 3 paper 1.txt",
            "pages": [(1, 16)],
            "title": "Comparing Random Forest with Logistic Regression for Predicting Class-Imbalanced Civil War Onset Data (2016)"
        },
        "paper_b": {
            "filename": "Classifiers paper 2.txt",
            "pages": [(1, 4)],
            "title": "Comparing Random Forest with Logistic Regression for Predicting Class-Imbalanced Civil War Onset Data: A Comment (2019)"
        }
    },

    "pair3": {
        "paper_a": {
            "filename": "ImageNet-trained CNNs are not biased towards texture paper 3.txt",
            "pages": [(1, 10)],
            "title": "ImageNet-trained CNNs are Biased Towards Texture (2019)"
        },
        "paper_b": {
            "filename": "CNNs paper2.txt",
            "pages": [(1, 11)],
            "title": "ImageNet-trained CNNs are not biased towards texture (2025)"
        }
    }
}


def extract_selected_pages(text, page_ranges):
    markers = list(re.finditer(r"--- PAGE (\d+) ---", text))

    if not markers:
        raise ValueError("No page markers found in the source text.")

    selected = []

    for index, marker in enumerate(markers):
        page_number = int(marker.group(1))

        if index + 1 < len(markers):
            end_position = markers[index + 1].start()
        else:
            end_position = len(text)

        page_text = text[marker.start():end_position]

        include = any(
            start <= page_number <= end
            for start, end in page_ranges
        )

        if include:
            selected.append(page_text.strip())

    return "\n\n".join(selected)


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    total_files = 0

    for pair_id, papers in PAPER_SELECTIONS.items():
        print(f"\nPreparing {pair_id}...")

        pair_output = OUTPUT_DIR / pair_id
        pair_output.mkdir(parents=True, exist_ok=True)

        for role, details in papers.items():
            source_path = CLEANED_DIR / pair_id / details["filename"]

            if not source_path.exists():
                raise FileNotFoundError(
                    f"Source file not found: {source_path}"
                )

            original_text = source_path.read_text(encoding="utf-8")

            selected_text = extract_selected_pages(
                original_text,
                details["pages"]
            )

            if not selected_text.strip():
                raise ValueError(
                    f"No text extracted for {pair_id}/{role}"
                )

            output_text = (
                f"PAIR: {pair_id}\n"
                f"DOCUMENT: {role}\n"
                f"TITLE: {details['title']}\n"
                f"SOURCE FILE: {details['filename']}\n"
                f"SELECTED PDF PAGE RANGES: {details['pages']}\n"
                f"\n{'=' * 70}\n\n"
                f"{selected_text}\n"
            )

            output_path = pair_output / f"{role}.txt"
            output_path.write_text(output_text, encoding="utf-8")

            print(f"  Created: {output_path}")
            print(f"  Characters: {len(output_text):,}")

            total_files += 1

    print("\n" + "=" * 60)
    print(f"SUCCESS: Prepared {total_files} experiment input files.")
    print(f"Output directory: {OUTPUT_DIR}")
    print("=" * 60)


if __name__ == "__main__":
    main()

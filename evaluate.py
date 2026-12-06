
import json
import csv
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent

GOLD_DIR = PROJECT_DIR / "gold_labels"
OUTPUT_DIR = PROJECT_DIR / "outputs"

STRATEGIES = [
    "zero_shot",
    "structured_comparison"
]

PAIRS = [
    "pair1",
    "pair2",
    "pair3"
]


def load_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def main():

    evaluation_rows = []

    print("=" * 75)
    print("SCIENTIFIC CONFLICT DETECTION - EVALUATION")
    print("=" * 75)

    for pair_id in PAIRS:

        gold_path = GOLD_DIR / f"{pair_id}.json"
        gold = load_json(gold_path)

        print(f"\n{'=' * 75}")
        print(f"{pair_id.upper()}")
        print(f"Gold conflict type: {gold['conflict_type']}")
        print(f"Gold conflicting claim:\n{gold['conflicting_claim']}")

        for strategy in STRATEGIES:

            result_path = (
                OUTPUT_DIR / strategy / f"{pair_id}.json"
            )

            result = load_json(result_path)

            type_correct = (
                result["conflict_type"] == gold["conflict_type"]
            )

            print(f"\n--- {strategy.upper()} ---")
            print("Predicted type:", result["conflict_type"])
            print("Type correct:", "YES" if type_correct else "NO")
            print("Predicted claim:", result["conflicting_claim"])
            print("Explanation:", result["explanation"])

            evaluation_rows.append({
                "pair_id": pair_id,
                "strategy": strategy,
                "gold_conflict_type": gold["conflict_type"],
                "predicted_conflict_type": result["conflict_type"],
                "conflict_type_correct": (
                    "YES" if type_correct else "NO"
                ),
                "gold_claim": gold["conflicting_claim"],
                "predicted_claim": result["conflicting_claim"],
                "claim_correct_manual": "",
                "explanation_quality_1_to_5": "",
                "evaluation_notes": ""
            })

    # Save the evaluation template
    evaluation_path = PROJECT_DIR / "evaluation_results.csv"

    fieldnames = list(evaluation_rows[0].keys())

    with open(
        evaluation_path,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(evaluation_rows)

    # Calculate automatic conflict-type accuracy
    correct = sum(
        row["conflict_type_correct"] == "YES"
        for row in evaluation_rows
    )

    total = len(evaluation_rows)
    accuracy = (correct / total) * 100

    print("\n" + "=" * 75)
    print("AUTOMATIC EVALUATION SUMMARY")
    print("=" * 75)

    print(f"Correct conflict types: {correct}/{total}")
    print(f"Conflict-type accuracy: {accuracy:.2f}%")

    print("\nEvaluation file created:")
    print(evaluation_path)


if __name__ == "__main__":
    main()

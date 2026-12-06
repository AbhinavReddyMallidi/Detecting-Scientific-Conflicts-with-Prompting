
import json
import time
from pathlib import Path

import ollama


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

MODEL = "qwen2.5:3b"
NUM_CTX = 32768

PROJECT_DIR = Path(__file__).resolve().parent

INPUT_DIR = PROJECT_DIR / "experiment_inputs"
PROMPT_DIR = PROJECT_DIR / "prompts"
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

ALLOWED_CONFLICT_TYPES = {
    "contradictory_results",
    "methodological_disagreement",
    "replication_failure",
    "definition_scope_mismatch",
    "effect_size_disagreement",
    "outdated_information"
}

REQUIRED_FIELDS = {
    "conflicting_claim",
    "conflict_type",
    "explanation"
}


# --------------------------------------------------
# LOAD PROMPT
# --------------------------------------------------

def load_prompt(strategy):
    prompt_path = PROMPT_DIR / f"{strategy}.txt"

    if not prompt_path.exists():
        raise FileNotFoundError(
            f"Prompt file not found: {prompt_path}"
        )

    return prompt_path.read_text(encoding="utf-8")


# --------------------------------------------------
# LOAD PAPER TEXTS
# --------------------------------------------------

def load_papers(pair_id):
    pair_dir = INPUT_DIR / pair_id

    paper_a_path = pair_dir / "paper_a.txt"
    paper_b_path = pair_dir / "paper_b.txt"

    if not paper_a_path.exists():
        raise FileNotFoundError(paper_a_path)

    if not paper_b_path.exists():
        raise FileNotFoundError(paper_b_path)

    paper_a = paper_a_path.read_text(encoding="utf-8")
    paper_b = paper_b_path.read_text(encoding="utf-8")

    return paper_a, paper_b


# --------------------------------------------------
# VALIDATE MODEL OUTPUT
# --------------------------------------------------

def validate_result(result):
    if not isinstance(result, dict):
        raise ValueError("Model output is not a JSON object.")

    if set(result.keys()) != REQUIRED_FIELDS:
        raise ValueError(
            f"Unexpected JSON fields: {list(result.keys())}"
        )

    if result["conflict_type"] not in ALLOWED_CONFLICT_TYPES:
        raise ValueError(
            f"Invalid conflict type: {result['conflict_type']}"
        )

    for field in REQUIRED_FIELDS:
        if not isinstance(result[field], str) or not result[field].strip():
            raise ValueError(
                f"Field '{field}' is missing or empty."
            )

    return result


# --------------------------------------------------
# RUN ONE EXPERIMENT
# --------------------------------------------------

def run_one_experiment(pair_id, strategy, paper_a, paper_b):

    print("\n" + "=" * 65)
    print(f"PAIR: {pair_id} | STRATEGY: {strategy}")
    print("=" * 65)

    prompt_template = load_prompt(strategy)

    # Replace placeholders without disturbing JSON braces
    final_prompt = (
        prompt_template
        .replace("{paper_a}", paper_a)
        .replace("{paper_b}", paper_b)
    )

    print(f"Paper A characters: {len(paper_a):,}")
    print(f"Paper B characters: {len(paper_b):,}")
    print(f"Total prompt characters: {len(final_prompt):,}")
    print(f"Calling Ollama model: {MODEL}")

    start_time = time.perf_counter()

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": final_prompt
            }
        ],
        format="json",
        options={
            "temperature": 0,
            "num_ctx": NUM_CTX,
            "num_predict": 512
        },
        stream=False
    )

    elapsed_time = time.perf_counter() - start_time

    raw_content = response["message"]["content"]

    # Save the original model response for inspection
    raw_dir = OUTPUT_DIR / "raw" / strategy
    raw_dir.mkdir(parents=True, exist_ok=True)

    raw_path = raw_dir / f"{pair_id}.txt"
    raw_path.write_text(raw_content, encoding="utf-8")

    # Parse and validate JSON
    result = json.loads(raw_content)
    validate_result(result)

    # Save clean JSON output
    result_dir = OUTPUT_DIR / strategy
    result_dir.mkdir(parents=True, exist_ok=True)

    result_path = result_dir / f"{pair_id}.json"

    result_path.write_text(
        json.dumps(result, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("\nMODEL RESULT:")
    print(json.dumps(result, indent=4, ensure_ascii=False))

    print(f"\nTime taken: {elapsed_time:.2f} seconds")
    print(f"Saved JSON: {result_path.relative_to(PROJECT_DIR)}")
    print(f"Saved raw response: {raw_path.relative_to(PROJECT_DIR)}")

    return elapsed_time


# --------------------------------------------------
# MAIN EXPERIMENT
# --------------------------------------------------

def main():

    print("=" * 65)
    print("SCIENTIFIC CONFLICT DETECTION EXPERIMENT")
    print("=" * 65)

    print(f"Model: {MODEL}")
    print(f"Context window setting: {NUM_CTX}")
    print("Prompting strategies:", ", ".join(STRATEGIES))
    print("Paper pairs:", ", ".join(PAIRS))

    total_start = time.perf_counter()
    successful = 0
    failed = 0

    for pair_id in PAIRS:

        # Load each pair once. Both strategies receive identical texts.
        try:
            paper_a, paper_b = load_papers(pair_id)
        except Exception as error:
            print(f"\nERROR loading {pair_id}: {error}")
            failed += len(STRATEGIES)
            continue

        for strategy in STRATEGIES:

            try:
                run_one_experiment(
                    pair_id,
                    strategy,
                    paper_a,
                    paper_b
                )
                successful += 1

            except Exception as error:
                failed += 1

                print("\nEXPERIMENT FAILED")
                print(f"Pair: {pair_id}")
                print(f"Strategy: {strategy}")
                print(f"Error: {type(error).__name__}: {error}")

    total_time = time.perf_counter() - total_start

    print("\n" + "=" * 65)
    print("EXPERIMENT SUMMARY")
    print("=" * 65)

    print(f"Successful experiments: {successful}")
    print(f"Failed experiments: {failed}")
    print(f"Total experiments: {successful + failed}")
    print(f"Total execution time: {total_time:.2f} seconds")

    print("\nCheck the outputs folder for generated results.")


if __name__ == "__main__":
    main()

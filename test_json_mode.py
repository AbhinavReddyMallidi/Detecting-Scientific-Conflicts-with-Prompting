
import ollama
import json

MODEL = "qwen2.5:3b"

print(f"Testing JSON output with {MODEL}...")

try:
    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": """
                Return a JSON object with exactly these fields:
                conflicting_claim, conflict_type, explanation.

                Use this information:
                Paper A says Random Forest performs better.
                Paper B questions the evaluation methodology.

                The conflict type should be methodological_disagreement.
                """
            }
        ],
        format="json",
        options={
            "temperature": 0,
            "num_ctx": 32768
        },
        stream=False
    )

    result = response["message"]["content"]

    print("\nMODEL RESPONSE:")
    print(result)

    parsed = json.loads(result)

    required_fields = {
        "conflicting_claim",
        "conflict_type",
        "explanation"
    }

    assert set(parsed.keys()) == required_fields

    print("\nSUCCESS: Valid JSON received from Ollama.")
    print("Conflict type:", parsed["conflict_type"])

except Exception as error:
    print("\nTEST FAILED:")
    print(type(error).__name__, error)

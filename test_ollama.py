
import ollama

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": "What is a scientific research conflict? Explain in two sentences."
        }
    ]
)

print("\nOllama response:")
print(response["message"]["content"])

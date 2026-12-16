from transformers import pipeline

MODEL_NAME = "HuggingFaceTB/SmolLM2-360M-Instruct"

print("Loading text-generation model...")
generator = pipeline(
    "text-generation",
    model=MODEL_NAME,
    device="cpu",
)
print("Model ready.")

question = input("Enter a prompt: ").strip()

if not question:
    print("Please enter a prompt.")
else:
    messages = [{"role": "user", "content": question}]

    result = generator(
        messages,
        max_new_tokens=120,
        do_sample=True,
        temperature=0.7,
    )

    generated_messages = result[0]["generated_text"]
    print("\nGenerated response:\n")
    print(generated_messages[-1]["content"])
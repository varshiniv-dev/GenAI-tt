
import ollama

question = input("Enter your question: ")

models = ["llama3.2", "qwen2.5:3b"]

for model in models:
    print("\n" + "=" * 40)
    print("AI Model:", model)
    print("=" * 40)

    try:
        response = ollama.chat(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        answer = response["message"]["content"]
        print(answer)

    except Exception as e:
        print("Error:", e)
import ollama

question = input("Ask a question: ")

response = ollama.chat(
    model="llama3.2",
    messages=[
        {"role": "user", "content": question}
    ]
)

print("\nAI:", response["message"]["content"])
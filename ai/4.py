import ollama

topic = input("Enter quiz topic: ")

prompt = f"""
Create 5 multiple-choice questions about {topic}.

Each question should have:
A. Option
B. Option
C. Option
D. Option

Give the correct answer after each question.
"""

response = ollama.chat(
    model="llama3.2",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print("\nGenerated Quiz:")
print(response["message"]["content"])
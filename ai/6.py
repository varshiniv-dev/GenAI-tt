import ollama

requirement = input("What program do you want? ")

prompt = f"""
Write a simple Python program for:

{requirement}

Explain the program briefly.
"""

response = ollama.chat(
    model="llama3.2",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print("\nGenerated Program:")
print(response["message"]["content"])
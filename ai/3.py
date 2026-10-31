import ollama

purpose = input("Enter email purpose: ")

prompt = f"""
Write a short and professional email for this purpose:

{purpose}

Use simple and polite English.
"""

response = ollama.chat(
    model="llama3.2",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print("\nGenerated Email:")
print(response["message"]["content"])
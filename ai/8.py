import ollama

product = input("Enter product name: ")

prompt = f"""
Create a short product description for:

{product}

Include:
- Product features
- Benefits
- A short attractive description

Use simple English.
"""

response = ollama.chat(
    model="llama3.2",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print("\nProduct Description:")
print(response["message"]["content"])
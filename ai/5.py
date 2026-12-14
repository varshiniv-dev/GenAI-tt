import ollama

text = input("Enter English sentence: ")
language = input("Translate into: ")

prompt = f"""
Translate the following sentence into {language}:

{text}
"""

response = ollama.chat(
    model="llama3.2",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print("\nTranslation:")
print(response["message"]["content"])
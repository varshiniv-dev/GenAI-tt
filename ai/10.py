
import ollama

business = input("Enter business or product: ")
platform = input("Platform (Instagram, LinkedIn, Facebook): ")
audience = input("Target audience: ")

prompt = f"""
Create a social media post for {business}.

Platform: {platform}
Target audience: {audience}

Include:
- An attention-grabbing opening
- A short promotional message
- A call to action
- Relevant hashtags

Keep the content concise and attractive.
Do not invent discounts or offers.
"""

response = ollama.chat(
    model="llama3.2",
    messages=[{"role": "user", "content": prompt}]
)

print("\nSocial Media Post:")
print(response["message"]["content"])

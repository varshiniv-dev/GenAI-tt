
import ollama

name = input("Enter your name: ")
skills = input("Enter your skills: ")
experience = input("Enter experience or fresher: ")
job = input("Enter target job role: ")

prompt = f"""
Create a professional resume summary.

Name: {name}
Skills: {skills}
Experience: {experience}
Target role: {job}

Write 4 to 6 sentences.
Highlight relevant skills and career goals.
Do not invent qualifications or experience.
"""

response = ollama.chat(
    model="llama3.2",
    messages=[{"role": "user", "content": prompt}]
)

print("\nResume Summary:")
print(response["message"]["content"])

import os
from dotenv import load_dotenv
from groq import Groq

# Load .env from parent directory
load_dotenv("../.env")

client = Groq(api_key=os.environ["GROQ_API_KEY"])

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": "Say hello and tell me what you can do in 2 sentences."}
    ]
)

print("✅ Groq connected!")
print(response.choices[0].message.content)
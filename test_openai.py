import os
from openai import OpenAI
from dotenv import load_dotenv

# Load your .env file
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

try:
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": "Hello, can you read me?"}],
        max_tokens=20
    )
    print("✅ API call succeeded!")
    print("Assistant reply:", response.choices[0].message.content.strip())

except Exception as e:
    print("❌ API call failed.")
    print(e)

import os
from groq import Groq  # 🔥 MISSING IMPORT (ADD THIS)
from dotenv import load_dotenv  # (if using .env)

load_dotenv()  # Load API key from .env file

# 🔥 MISSING LINE (THIS CREATES THE CLIENT OBJECT)
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_nova(prompt):
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": "You are Nova, a fast multitasking AI assistant."},
                {"role": "user", "content": prompt}
            ],
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Nova AI Error: {e}"



# Test Run
if __name__ == "__main__":
    print("Initializing Nova AI (Groq Brain)...")
    user_input = input("You: ")
    reply = ask_nova(user_input)
    print("Nova:", reply)

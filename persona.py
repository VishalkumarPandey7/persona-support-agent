from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def detect_persona(user_input):

    prompt = f"""
    You are a classifier.

    Classify the following customer message into ONLY ONE of these personas:
    1. Technical Expert
    2. Frustrated User
    3. Business Executive

    Message:
    {user_input}

    Only return the persona name exactly as written above.
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content.strip()
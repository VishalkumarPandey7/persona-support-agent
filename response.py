from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_response(persona, user_input, kb_content):

    if persona == "Technical Expert":
        tone_instruction = "Respond concisely with technical clarity. Avoid emotional language. Be precise."
    
    elif persona == "Frustrated User":
        tone_instruction = "Start with empathy and apology. Be supportive and reassuring. Keep tone calm and helpful."
    
    elif persona == "Business Executive":
        tone_instruction = "Provide a high-level summary. Focus on business impact, resolution timeline, and key insights."

    else:
        tone_instruction = "Respond professionally and clearly."

    prompt = f"""
    You are an AI Customer Support Agent.

    Persona: {persona}
    Tone Guideline: {tone_instruction}

    Customer Message:
    {user_input}

    Relevant Knowledge Base Information:
    {kb_content}

    Generate a final support response aligned with the persona and tone.
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content.strip()
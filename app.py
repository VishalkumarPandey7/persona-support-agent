import streamlit as st
import uuid
import json

from persona import detect_persona
from kb import retrieve_kb
from response import generate_response
from escalation import check_escalation

st.set_page_config(page_title="Persona Adaptive Support Agent", layout="wide")

st.title("🤖 Persona-Adaptive Customer Support Agent")

# ---------------- INITIAL GREETING ----------------
if "history" not in st.session_state:
    st.session_state.history = [
        {
            "role": "ai",
            "message": "Hello 👋 I'm your AI Support Assistant. How can I help you today?"
        }
    ]

# ---------------- USER INPUT ----------------
user_input = st.chat_input("Type your message here...")

if user_input:

    # Add customer message
    st.session_state.history.append({
        "role": "customer",
        "message": user_input
    })

    persona = detect_persona(user_input)
    kb_content = retrieve_kb(user_input)

    with st.spinner("Analyzing persona and retrieving knowledge..."):

        if check_escalation(user_input):

            ticket_id = str(uuid.uuid4())[:8]

            ticket_data = {
                "ticket_id": ticket_id,
                "persona": persona,
                "latest_issue": user_input,
                "conversation_history": st.session_state.history,
                "status": "Pending Executive Response"
            }

            with open("tickets.json", "a") as f:
                json.dump(ticket_data, f, indent=4)
                f.write("\n")

            st.session_state.history.append({
                "role": "ai",
                "message": f"🚨 Escalation Required.\nTicket ID: {ticket_id}\nYour case has been transferred to a human executive."
            })

        else:
            response = generate_response(persona, user_input, kb_content)

            st.session_state.history.append({
                "role": "ai",
                "message": f"(Persona: {persona})\n\n{response}"
            })

# ---------------- CHAT DISPLAY ----------------
for chat in st.session_state.history:
    if chat["role"] == "customer":
        with st.chat_message("user"):
            st.write(chat["message"])
    else:
        with st.chat_message("assistant"):
            st.write(chat["message"])
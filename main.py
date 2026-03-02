import uuid
import json

from persona import detect_persona
from kb import retrieve_kb
from response import generate_response
from escalation import check_escalation


def main():

    print("=== Persona Adaptive Support Agent ===")
    print("Type 'exit' to quit.\n")

    conversation_history = []

    while True:

        user_input = input("Customer: ")

        if user_input.lower() == "exit":
            print("Exiting Support Agent.")
            break

        # Store customer message
        conversation_history.append({
            "role": "customer",
            "message": user_input
        })

        # Step 1: Detect Persona
        persona = detect_persona(user_input)
        print(f"\n[Detected Persona: {persona}]")

        # Step 2: Retrieve Knowledge
        kb_content = retrieve_kb(user_input)

        # Step 3: Escalation Check
        if check_escalation(user_input):

            ticket_id = str(uuid.uuid4())[:8]

            ticket_data = {
                "ticket_id": ticket_id,
                "persona": persona,
                "latest_issue": user_input,
                "conversation_history": conversation_history,
                "status": "Pending Executive Response"
            }

            # Save ticket to JSON file
            with open("tickets.json", "a") as f:
                json.dump(ticket_data, f, indent=4)
                f.write("\n")

            print("\n=== ESCALATION REQUIRED ===")
            print(f"Ticket ID: {ticket_id}")
            print(f"Persona: {persona}")
            print("\n--- Conversation History ---")

            for entry in conversation_history:
                print(f"{entry['role'].upper()}: {entry['message']}")

            print("\nStatus: Pending Executive Response")
            print("Case transferred to human executive.\n")
            print("---------------------------------\n")

            continue

        # Step 4: Generate AI Response
        final_response = generate_response(persona, user_input, kb_content)

        # Store AI response
        conversation_history.append({
            "role": "ai",
            "message": final_response
        })

        print("\nAI Support Agent:")
        print(final_response)
        print("\n---------------------------------\n")


if __name__ == "__main__":
    main()
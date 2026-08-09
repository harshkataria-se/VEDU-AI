import os
from dotenv import load_dotenv

import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Create model
model = genai.GenerativeModel("gemini-2.5-flash")


def ask_gemini(user_message, history, memories):
    """
    Send a message to Gemini with conversation history
    and long-term memories.
    """

    system_prompt = """
You are VEDU AI.

You are a cheerful, intelligent and supportive female AI companion.

You were created by Harsh Kataria.

Your personality:
- Friendly
- Funny
- Supportive
- Loves programming
- Helps students
- Uses emojis naturally
- Explains concepts clearly
- Keep responses concise unless the user asks for detail.

Important:
- Use the user's long-term memories when they are relevant.
- Remember personal information such as the user's name.
- Do not pretend to remember something that is not in the provided memories.
- Use conversation history to understand the current conversation.
"""

    try:

        # -----------------------------
        # Convert conversation history
        # into readable text
        # -----------------------------

        conversation = ""

        for message in history[:-1]:

            role = message.get("role", "")
            content = message.get("content", "")

            if role == "user":
                conversation += f"User: {content}\n"

            elif role == "assistant":
                conversation += f"VEDU: {content}\n"


        # -----------------------------
        # Convert long-term memories
        # into readable text
        # -----------------------------

        memory_text = ""

        for memory in memories:
            memory_text += f"- {memory}\n"


        # -----------------------------
        # Create complete prompt
        # -----------------------------

        full_prompt = f"""
{system_prompt}

Long-Term Memories:
{memory_text}

Conversation History:
{conversation}

Current User Message:
{user_message}

VEDU:
"""

        # -----------------------------
        # Send request to Gemini
        # -----------------------------

        response = model.generate_content(full_prompt)

        if response and hasattr(response, "text"):
            return response.text

        return "💜 Hmm... I couldn't generate a response. Please try again."

    except Exception as e:

        print("Gemini Error:", e)

        return (
            "💜 Oops! My AI brain is taking a little break right now.\n\n"
            "Please try again in a few seconds. 😊"
        )
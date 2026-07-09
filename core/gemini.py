import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Create model
model = genai.GenerativeModel("gemini-2.5-flash")


def ask_gemini(user_message):
    """
    Send a message to Gemini and return the response.
    """

    system_prompt = """
You are VEDU AI.

You are a cheerful female AI assistant.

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
"""

    response = model.generate_content(
        [
            system_prompt,
            user_message
        ]
    )

    return response.text
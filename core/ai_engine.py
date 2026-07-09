from core.gemini import ask_gemini
import random
from core.personality import FEATURES
from core.personality import GOODBYE

thinking_messages = [

    "🧠 Thinking...",

    "☕ Brewing an answer...",

    "⚡ Connecting neurons...",

    "🚀 Processing your request...",

    "💜 Thinking carefully..."
]

def get_response(message):

    msg = message.lower()

    greetings = [
        "Hey Harsh! 👋",
        "Hello! 😊",
        "Nice to see you again! 💜",
        "Welcome back! 🚀"
    ]

    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs. 😂",
        "Debugging: removing the needles from the haystack you built yourself. 😆",
        "There are only 10 kinds of people... those who understand binary and those who don't."
    ]

    motivation = [
        "Every expert was once a beginner. 🚀",
        "One line of code every day is still progress.",
        "Keep building. Future you will thank you."
    ]

    if "hello" in msg or "hi" in msg:
        return random.choice(greetings)

    elif "joke" in msg:
        return random.choice(jokes)

    elif "motivate" in msg:
        return random.choice(motivation)

    elif "what can you do" in msg:
        return FEATURES

    elif "who are you" in msg:
        return """
I'm **VEDU AI** 🤖

Created by **Harsh Kataria**

Future Software Engineer's AI Companion 💜
"""

    elif "bye" in msg:
        return random.choice(GOODBYE)

    return ask_gemini(message)
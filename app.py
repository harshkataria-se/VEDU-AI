import streamlit as st
from core.ai_engine import get_response
import time
from core.ai_engine import thinking_messages
from datetime import datetime

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(
    page_title="VEDU AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------
# Load CSS
# ----------------------------
def load_css():
    with open("css/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content":
            "Hi! 👋 I'm **VEDU AI**.\n\nI'm your AI companion. Ask me anything!"
        }
    ]

# ----------------------------
# Sidebar
# ----------------------------
with st.sidebar:

    st.title("🤖 VEDU AI")

    st.success("🟢 Online")

    st.metric(
        "Messages",
        len(st.session_state.get("messages", []))
    )

    st.metric(
        "Version",
        "1.1"
    )

    st.metric(
        "AI",
        "✨ Gemini 2.5 Flash"
    )
    st.divider()

if st.button("🗑️ Clear Chat", use_container_width=True):

    st.session_state.messages = [
        {
            "role": "assistant",
            "content":
            """👋 Hey!

I'm **VEDU AI** 💜

Your personal AI companion.

Ready for a fresh conversation! 🚀
"""
        }
    ]

    st.rerun()

    st.divider()

    st.info("Your Personal AI Companion 💜")

    st.divider()

    st.caption("Created by")

    st.write("**Harsh Kataria** 🦾")

# ----------------------------
# Main Title
# ----------------------------
st.title("🤖 VEDU AI")

st.caption("Your Personal AI Companion 💜")

# ----------------------------
# Chat Memory
# ----------------------------

st.subheader("⚡ Quick Actions")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("😂 Joke"):
        st.session_state.quick_prompt = "tell me a joke"

with col2:
    if st.button("🚀 Motivate"):
        st.session_state.quick_prompt = "motivate me"

with col3:
    if st.button("🧠 About You"):
        st.session_state.quick_prompt = "who are you"



# ----------------------------
# Show Previous Messages
# ----------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ----------------------------
# Chat Input
# ----------------------------
prompt = st.chat_input("Type your message...")

if "quick_prompt" in st.session_state:
    prompt = st.session_state.quick_prompt
    del st.session_state.quick_prompt

    # Temporary AI Reply
    

if prompt:

    # Save user's message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        import random

        with st.spinner(random.choice(thinking_messages)):

            time.sleep(1.2)

            reply = get_response(
            prompt,
            st.session_state.messages
            )

            placeholder = st.empty()

            typed = ""

            for word in reply.split():

                typed += word + " "

                placeholder.markdown(typed)

                time.sleep(0.05)

    st.session_state.messages.append(
    

    {
    "role": "assistant",
    "content": reply,
    "time": datetime.now().strftime("%H:%M")
    }
    )
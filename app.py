import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Assistant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.header("Chat Controls")

    if st.button("🗑️ New Chat"):
        st.session_state.messages = []
        st.rerun()

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Type your message...")

if prompt:

    # Store user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Build conversation context
    conversation = ""

    for msg in st.session_state.messages:
        conversation += f"{msg['role']}: {msg['content']}\n"

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            try:
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=conversation
                )

                reply = response.text

            except Exception as e:
                reply = f"⚠️ Gemini API Error: {str(e)}"

            st.markdown(reply)

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from memory import load_memory, save_memory

# -----------------------------
# Load API Key
# -----------------------------
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# -----------------------------
# Page Settings
# -----------------------------
st.set_page_config(
    page_title="Personal AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------
# Load CSS
# -----------------------------
with open("style.css", "r") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# -----------------------------
# Title
# -----------------------------
st.title("🤖 Personal AI Assistant")
st.subheader("Your Smart AI Chatbot")
st.caption("Powered by Google Gemini Flash")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("🤖 AI Assistant")
st.sidebar.success("🟢 Online")
st.sidebar.write("Welcome, Ali 👋")
st.sidebar.divider()

# -----------------------------
# Load Memory
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = load_memory()

# -----------------------------
# Display Old Messages
# -----------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["text"])

# -----------------------------
# Chat Input
# -----------------------------
user = st.chat_input("Type your message...")

if user:

    with st.chat_message("user"):
        st.markdown(user)

    st.session_state.messages.append({
        "role": "user",
        "text": user
    })

    conversation = ""

    for msg in st.session_state.messages:
        conversation += f"{msg['role']}: {msg['text']}\n"

    try:

        with st.spinner("🤖 Thinking..."):

            response = client.models.generate_content(
                model="gemini-flash-latest",
                contents=conversation
            )

            reply = response.text

    except Exception as e:

        reply = f"❌ {e}"

    with st.chat_message("assistant"):
        st.markdown(reply)

    st.session_state.messages.append({
        "role": "assistant",
        "text": reply
    })

    save_memory(st.session_state.messages)
    # -----------------------------
# Sidebar Options
# -----------------------------
st.sidebar.title("Options")

st.sidebar.write(f"💬 Total Messages: {len(st.session_state.messages)}")
st.sidebar.metric("Messages", len(st.session_state.messages))

if st.sidebar.button("🆕 New Chat"):
    st.session_state.messages = []
    save_memory([])
    st.rerun()

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []
    save_memory([])
    st.rerun()

# -----------------------------
# Download Chat
# -----------------------------
chat = ""

for msg in st.session_state.messages:
    chat += f"{msg['role']}: {msg['text']}\n\n"

st.sidebar.download_button(
    label="📥 Download Chat",
    data=chat,
    file_name="chat_history.txt",
    mime="text/plain"
)
if st.sidebar.button("ℹ About"):
    st.sidebar.write("""
Personal AI Assistant

Version : 1.0

Developer : Ali Abid
""")

# -----------------------------
# Sidebar Info
# -----------------------------
st.sidebar.divider()

st.sidebar.info("""
### 📌 Project Information

👨‍💻 Developer: **Ali Abid**

🤖 AI Model: **Gemini Flash**

🖥 Framework: **Streamlit**

💾 Memory: **JSON**
""")

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")

st.markdown(
"""
<div style="text-align:center;color:gray;">
Made with ❤️ by <b>Ali Abid</b><br>
Powered by Google Gemini
</div>
""",
unsafe_allow_html=True
)
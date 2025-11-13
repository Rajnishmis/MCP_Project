import streamlit as st
from dotenv import load_dotenv
import os
import requests
from openai import OpenAI
import pandas as pd

# --- Load environment variables ---
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

# --- Page Configuration ---
st.set_page_config(page_title="🤖 MCP Chatbot", layout="wide")
st.markdown(
    """
    <style>
        body {
            background-color: #0e1117;
        }
        .stChatMessage {
            padding: 10px;
            border-radius: 10px;
            margin-bottom: 10px;
        }
        .user-msg {
            background-color: #1f2937;
            color: white;
        }
        .bot-msg {
            background-color: #2563eb;
            color: white;
        }
        .dataframe {
            background-color: #111827 !important;
            color: white !important;
            border: 1px solid #2563eb;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title(" MCP Chatbot with User Management")

MCP_SERVER_URL = "http://localhost:8000"

if "messages" not in st.session_state:
    st.session_state["messages"] = []

# --- Chat Input ---
user_input = st.chat_input("💬 Type your message or command here...")

if user_input:
    st.session_state["messages"].append({"role": "user", "content": user_input})

    if user_input.lower().startswith("register"):
        parts = user_input.split(",")
        if len(parts) == 4:
            _, name, email, dob = parts
            resp = requests.post(
                f"{MCP_SERVER_URL}/tools/register_user/run",
                json={"name": name.strip(), "email": email.strip(), "dob": dob.strip()},
            )
            try:
                bot_reply = resp.json().get("result", " Failed to register user.")
            except Exception:
                bot_reply = " Server did not respond properly."
        else:
            bot_reply = " Use format: register, name, email, dob"

    elif "get users" in user_input.lower():
        resp = requests.post(f"{MCP_SERVER_URL}/tools/get_all_users/run", json={})
        try:
            users = resp.json().get("data", [])
        except Exception:
            users = []

        if users:
            df = pd.DataFrame(users, columns=["name", "email", "dob"])
            bot_reply = f"📋 Displaying {len(users)} registered users"
            st.markdown("### 👥 Registered Users")
            st.dataframe(df, use_container_width=True)
        else:
            bot_reply = "😕 No users found in database."

    else:
        # --- Normal conversation mode ---
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=st.session_state["messages"],
        )
        bot_reply = response.choices[0].message.content

    st.session_state["messages"].append({"role": "assistant", "content": bot_reply})

# --- Display conversation ---
for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        st.markdown(
            f"<div class='stChatMessage user-msg'>🧑‍💬 {msg['content']}</div>",
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"<div class='stChatMessage bot-msg'>🤖 {msg['content']}</div>",
            unsafe_allow_html=True,
        )

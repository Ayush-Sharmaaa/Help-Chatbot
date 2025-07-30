import streamlit as st
import json

# Load chat flow
with open("chatbot.json") as f:
    chat_data = json.load(f)

st.title("🛍️ Support Chatbot")

# Initialize history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "path" not in st.session_state:
    st.session_state.path = []

# Navigate through the nested structure
def get_current_level(data, path):
    level = data["Help Topics"]
    for key in path:
        level = level[key]
    return level

# Render chat history
for entry in st.session_state.chat_history:
    st.markdown(f"**You:** {entry['question']}")
    st.markdown(f"**Bot:** {entry['answer']}")

# Current level
current_level = get_current_level(chat_data, st.session_state.path)

# Display buttons
if isinstance(current_level, dict):
    st.markdown("### Choose an option:")
    for option in current_level:
        if st.button(option):
            if option == "Go Back":
                if st.session_state.path:
                    st.session_state.path.pop()
                    st.session_state.chat_history.pop()
                st.rerun()
            elif isinstance(current_level[option], dict):
                st.session_state.path.append(option)
                st.session_state.chat_history.append({"question": option, "answer": ""})
                st.rerun()
            else:
                st.session_state.path.append(option)
                st.session_state.chat_history.append({"question": option, "answer": current_level[option]})
                st.rerun()
else:
    st.success(current_level)
    if st.button("🔙 Start Over"):
        st.session_state.path = []
        st.session_state.chat_history = []
        st.rerun()

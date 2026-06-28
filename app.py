import streamlit as st
from main import agent_loop

st.set_page_config(
    page_title="AI Country Information Agent",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 AI Country Information Agent")
st.write("Ask me about any country!")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Ask about a country...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    response = agent_loop(user_input)

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })
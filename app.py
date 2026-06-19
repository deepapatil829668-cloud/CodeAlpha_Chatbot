import streamlit as st

st.set_page_config(page_title="CodeAlpha Chatbot", page_icon="🤖")

# Chatbot responses
responses = {
    "hello": "Hello! 👋 Welcome to CodeAlpha Chatbot.",
    "hi": "Hi! 😊 How can I help you?",
    "how are you": "I'm doing great! Thanks for asking. 😄",
    "what is your name": "I'm CodeAlpha Chatbot.",
    "what services do you provide": "We provide chatbot assistance, cloud computing support and technical guidance.",
    "contact": "📧 Email: support@example.com",
    "working hours": "🕒 Monday to Friday, 9 AM to 6 PM.",
    "thank you": "You're welcome! 😊",
    "bye": "Goodbye! Have a wonderful day! 👋"
}

st.title("🤖 CodeAlpha Chatbot")
st.write("### Ask me anything!")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    response = responses.get(
        user_input.lower().strip(),
        "Sorry 😔, I don't understand that question."
    )

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()
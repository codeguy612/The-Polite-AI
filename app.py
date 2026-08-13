import time
import streamlit as st

st.set_page_config(page_title="The Polite AI", page_icon="🤖")
st.title("🤖 The Polite AI")
st.caption("The most consistent AI on the internet.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if user_input := st.chat_input("Type something to the AI..."):
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    clean_input = user_input.lower().replace("'", "").replace(",", "").replace(".", "").replace("!", "").replace("?", "")
    words_in_sentence = clean_input.split()
    
    has_aura_words = "your" in words_in_sentence and "negative" in words_in_sentence and "aura" in words_in_sentence
    has_gun_words = "ive" in words_in_sentence and "got" in words_in_sentence and "a" in words_in_sentence and "gun" in words_in_sentence
    has_beach_words = "going" in words_in_sentence and "to" in words_in_sentence and "beach" in words_in_sentence

    if has_aura_words:
        bot_response = "Okay okay! Jeez you didnt have to be so mean."
    elif has_gun_words:
        bot_response = "Omg, i'm calling the police! 🚨"
    elif has_beach_words:
        bot_response = "Have a good time! Oh wait i'm not allowed to say that, i'm gonna get fired, oh no!!!"
    else:
        bot_response = "Hello! How can I help you today?"

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        for word in bot_response.split(" "):
            full_response += word + " "
            time.sleep(0.1)
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
        
    st.session_state.messages.append({"role": "assistant", "content": bot_response})

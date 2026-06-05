import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

# Create Groq model
model = ChatGroq(
    model_name="llama-3.1-8b-instant",
    temperature=0.7,
    max_tokens=500
)
# Streamlit UI
st.set_page_config(page_title="Groq Chatbot")

st.title("Groq Chatbot")

if 'messages' not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
    
#user input 
prompt=st.chat_input("Ask your question")
if prompt:
    st.session_state.messages.append({"role":"user","content":prompt})
    with st.chat_message("user"):
        st.write(prompt)
#final prompt
final_prompt=f"""Answer the followig quetsion in excatly 2 bullet points .
        Quetsion:
        {prompt}"""

#call groq
response=model.invoke(final_prompt)
answer=response.content

#show ai messages
with st.chat_message("Assistant"):
    gen=(ch for ch in answer)
    st.write_stream(gen)
    st.session_state.messages.append({"role":"assistant","content":answer})

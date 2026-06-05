import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

# Create Groq model
model = ChatGroq(
    model_name="llama-3.1-8b-instant",
    temperature=0.7,
    
)

st.set_page_config(page_title="Groq Chatbot")

st.title("Groq Chatbot interview questions Generator")

technology=st.text_input("Enter Technology name:")
Experience=st.selectbox("Enter Experience Level",["Fresher","Intermediate","Advanced"])

if st.button("Submit",type="primary"):
    if technology:
                                prompt=f"""Generate 10 interview questions for  a {Experience} in {technology}.
                                            Return only the questions in numbered format."""
                                response=model.invoke(prompt)
                                st.subheader("Interview Questions Generated:")
                                gen=(ch for ch in response.content)
                                st.write_stream(gen)
    else:
        st.warning("Please enter valid technology.")


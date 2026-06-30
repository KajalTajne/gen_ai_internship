# pip3 install langchain langchain_community langchain_openai langchain_chroma 

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.embeddings import init_embeddings
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
import streamlit as st
import pandas as pd
users_df = pd.read_csv("users.csv")
# load all the keys from .env file
load_dotenv()

# ---------------- LOGIN ---------------- #


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


def authenticate(username, password):
    user = users_df[
        (users_df["username"] == username) &
        (users_df["password"] == password)
    ]

    return not user.empty


if not st.session_state.logged_in:

    st.title("🎓 SunBeam Course Assistant")

    st.subheader("Login")

    username = st.text_input("Username")

    password = st.text_input("Password", type="password")

    login = st.button("Login")

    if login:
        if authenticate(username, password):
            st.session_state.logged_in = True
            st.success("Login Successful")
            st.rerun()
        else:
            st.error("Invalid Username or Password")

    st.stop()



# create embeddings
embeddings= init_embeddings(
    model="text-embedding-nomic-embed-text-v1.5-embedding",
    provider="openai",
    base_url="http://127.0.0.1:1234/v1",
    api_key="not-needed",
    check_embedding_ctx_length=False
    )

# load vector_store
vector_store = Chroma(
    collection_name="my_collection",
    persist_directory="./knowledge_base",
    embedding_function=embeddings
)

template = """
You are SunBeam Course Assistant.

Use ONLY the information provided in the context below.

Rules:
- Do not make up facts.
- Do not answer from your own knowledge.
- If the answer is not in the context, say:
  "I couldn't find this information in the SunBeam knowledge base."
-if user asks to name courses show  only the Name Course from knowledge base.
5. Whenever possible include:
   - Course Name
   - Duration
   - Fees
   - Schedule
   - Timings
   - Target Audience
   - Prerequisites
   - Syllabus
- Provide complete details available in the context.
- Be accurate and well structured.

Context:
{context}

Question:
{question}

Answer:
"""

# create llm
model = ChatGroq(
    model_name="llama-3.1-8b-instant",
    #temperature=0.1,
    streaming=True
)

# set the streamlit UI
col1, col2 = st.columns([6, 1])

with col1:
    st.title("🎓 SunBeam Chat Assistant")

with col2:
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

# get the question from user
with st.sidebar:
    st.title("Techniques")
    option=st.selectbox("select Technique",["Naive Rag","Agentic Rag"])
if option=="Naive Rag":
        st.subheader("Naive Rag:")
        question = st.chat_input("Enter Your Question> ")
        if question:
                        with st.chat_message("user"):
                            st.write(question)
            # find the similar documents from vector_store
                            docs=vector_store.search(
                            question, search_type="similarity",k=30
                            )
                            context="\n\n".join(doc.page_content for doc in docs)
    

                # create the prompt template
                            prompt_template = ChatPromptTemplate.from_template(template=template)

        # set the variables and create the prompt
                            prompt = prompt_template.invoke({
                            "question": question,
                            "context": context
                                })
                            with st.chat_message("assistant"):
                                response_placeholder = st.empty()
                                response = ""

                                for chunk in model.stream(prompt):
                                            if chunk.content:
                                                response += chunk.content
                                            response_placeholder.markdown(response)
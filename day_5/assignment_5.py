import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent

from tools import calculator
from tools import currency_converter
from tools import latest_news

load_dotenv()

st.title("Multi-Agent AI Assistant")

llm = ChatGroq(
    model_name="llama-3.1-8b-instant",
    streaming=True,
)

agent = create_react_agent(
    model=llm,
    tools=[calculator, currency_converter, latest_news]
)

question = st.text_input("Ask your question")

if st.button("Submit"):

    if question:

        response = agent.invoke(
            {
                "messages": [
                    ("user", question)
                ]
            }
        )

        st.subheader("Answer")

        st.write(response["messages"][-1].content)
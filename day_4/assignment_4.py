import os
import pandas as pd
import streamlit as st

from pandasql import sqldf

from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

###############################
# LLM
###############################

llm =  ChatGroq(
    model_name="llama-3.1-8b-instant",
    #temperature=0.1,
    streaming=True
)
###############################
# Streamlit UI
###############################

st.set_page_config(page_title="CSV Explainer Chatbot")

st.title("📊 CSV Explainer Chatbot")

uploaded_file = st.file_uploader(
    "Upload CSV",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.success("CSV Loaded Successfully")

    st.subheader("Preview")

    st.dataframe(df.head())

    #####################################
    # Schema
    #####################################

    st.subheader("Schema")

    schema = pd.DataFrame({
        "Column": df.columns,
        "Datatype": df.dtypes.astype(str)
    })

    st.table(schema)

    #####################################
    # Question
    #####################################

    question = st.text_input("Ask your question")

    if st.button("Generate Answer"):

        if question != "":

            schema_text = ""

            for col in df.columns:
                schema_text += f"{col} ({df[col].dtype})\n"

            prompt = f"""
You are an SQL Expert.

Table name is data.

Schema:

{schema_text}

Convert the following question into ONLY SQL.

Question:
{question}

Rules:

1. Return ONLY SQL.
2. Do not write explanation.
3. Do not use markdown.
4. SQL should work on SQLite.
"""

            sql = llm.invoke(prompt).content.strip()

            sql = sql.replace("```sql", "")
            sql = sql.replace("```", "")

            st.subheader("Generated SQL")

            st.code(sql)

            try:

                result = sqldf(sql, {"data": df})

                st.subheader("Output")

                st.dataframe(result)

                explain_prompt = f"""
Question:

{question}

SQL:

{sql}

Output:

{result.to_string(index=False)}

Explain this result in simple English.
"""

                explanation = llm.invoke(explain_prompt).content

                st.subheader("Explanation")

                st.write(explanation)

            except Exception as e:

                st.error(e)
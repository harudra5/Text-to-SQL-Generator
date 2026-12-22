import streamlit as st
from src.sql_generator import generate_sql

st.title("Text-to-SQL Generator")

database_context = st.text_area("Enter Database Schema")

question = st.text_input("Enter your question")

if st.button("Generate SQL"):
    try:
        result = generate_sql(database_context, question)
        st.json(result)

    except ValueError as e:
        st.warning(str(e))

    except RuntimeError as e:
        st.error(str(e))
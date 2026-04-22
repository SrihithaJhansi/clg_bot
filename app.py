import streamlit as st
from agent import handle_query

st.title("Stock Insights AI Agent")

query = st.text_input("Ask about stocks")

if st.button("Run"):
    result = handle_query(query)

   
    if hasattr(result, "columns") and not result.empty:
        st.line_chart(result["Close"])

    
    elif isinstance(result, dict):
        st.json(result)

    
    elif isinstance(result, list):
        for item in result:
            st.write(item)

    else:
        st.write(result)
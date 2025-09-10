import streamlit as st
import time
from backend import answer
st.title("📚 Ask any questions 📖")
st.markdown(
    """
    <style>
    .stApp {
        background-color: lightpink;
    }
    </style>
    """,
     unsafe_allow_html=True
)
question =st.text_input("Ask me anything..")
 
btn = st.button("submit")

if btn:
    with st.spinner("Loading....."):
        time.sleep(5)
        answer=answer(question)
        st.write(answer)
    st.write(answer)

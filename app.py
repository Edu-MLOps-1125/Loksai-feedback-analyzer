import streamlit as st
from model import analyze_sentiment

st.set_page_config(page_title="Sentiment Analyzer", layout="centered")

st.title("Loksai MLOps Training Feedback - Sentiment Analyzer")
st.write("Enter text and the ML model will analyze sentiment.")

text = st.text_area("Enter your feedback:")

if st.button("Analyze"):
    if text.strip():
        result = analyze_sentiment(text)
        st.success(f"Sentiment: {result}")
    else:
        st.warning("Please type something before analyzing.")

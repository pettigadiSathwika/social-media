import streamlit as st
from textblob import TextBlob

st.title("Live Sentiment Prediction")

# User Input
user_text = st.text_area("Enter Tweet Text")

# Predict Button
if st.button("Predict Sentiment"):

    analysis = TextBlob(user_text)

    polarity = analysis.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive 😀"

    elif polarity < 0:
        sentiment = "Negative 😡"

    else:
        sentiment = "Neutral 😐"

    st.subheader("Prediction Result")

    st.success(sentiment)
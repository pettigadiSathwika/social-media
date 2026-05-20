import streamlit as st
import pandas as pd

st.set_page_config(page_title="Twitter Sentiment Dashboard")

st.title("Twitter Sentiment Analysis")

df = pd.read_csv("data/twitter_training.csv")

st.write("Dataset Preview")
st.dataframe(df.head())
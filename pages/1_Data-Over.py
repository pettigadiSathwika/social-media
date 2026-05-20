import streamlit as st
import pandas as pd

st.title("Data Overview")

df = pd.read_csv("data/twitter_training.csv")

st.subheader("Dataset Shape")
st.write(df.shape)

st.subheader("Columns")
st.write(df.columns)

st.subheader("First 5 Rows")
st.dataframe(df.head())

st.subheader("Missing Values")
st.write(df.isnull().sum())
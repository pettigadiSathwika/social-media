import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Interactive Visualization")

# Load Data
df = pd.read_csv("data/twitter_training.csv")

# Sentiment Filter
sentiments = df["airline_sentiment"].unique()

selected_sentiment = st.selectbox(
    "Select Sentiment",
    sentiments
)

# Filter Data
filtered_df = df[
    df["airline_sentiment"] == selected_sentiment
]

st.write(filtered_df.head())

# Chart
count = filtered_df["airline"].value_counts()

fig, ax = plt.subplots()

ax.bar(count.index, count.values)

ax.set_xlabel("Airline")
ax.set_ylabel("Count")
ax.set_title(f"{selected_sentiment} Tweets by Airline")

plt.xticks(rotation=45)

st.pyplot(fig)
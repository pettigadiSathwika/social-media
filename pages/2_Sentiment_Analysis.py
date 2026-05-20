import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

st.title("Sentiment Analysis")

# Load Dataset
df = pd.read_csv("data/twitter_training.csv")

# Sentiment Count
sentiment_count = df["airline_sentiment"].value_counts()

# Bar Chart
st.subheader("Bar Chart")

fig, ax = plt.subplots()

ax.bar(sentiment_count.index, sentiment_count.values)

ax.set_xlabel("Sentiment")
ax.set_ylabel("Count")

st.pyplot(fig)

# Pie Chart
st.subheader("Pie Chart")

fig2, ax2 = plt.subplots()

ax2.pie(
    sentiment_count.values,
    labels=sentiment_count.index,
    autopct='%1.1f%%'
)

st.pyplot(fig2)

# Word Cloud
st.subheader("Word Cloud")

text = " ".join(df["text"].astype(str))

wordcloud = WordCloud(
    width=800,
    height=400,
    background_color='white'
).generate(text)

fig3, ax3 = plt.subplots()

ax3.imshow(wordcloud, interpolation='bilinear')
ax3.axis("off")

st.pyplot(fig3)
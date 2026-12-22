import streamlit as st
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def analyze_tweet(tweet):
    score = analyzer.polarity_scores(str(tweet))["compound"]
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    return "Neutral"

st.set_page_config(page_title="Tweet Sentiment Analysis", page_icon="💬")
st.title("Real-Time Tweet Sentiment Analysis")
st.write("Enter a tweet to identify whether its sentiment is positive, negative, or neutral.")

tweet = st.text_area("Enter your tweet")
if st.button("Analyze Sentiment"):
    if tweet.strip():
        result = analyze_tweet(tweet)
        st.success("Sentiment: " + result)
    else:
        st.warning("Please enter a tweet.")

st.subheader("Analyze tweets from a CSV file")
uploaded_file = st.file_uploader("Upload a CSV file with a column named 'tweet'", type=["csv"])
if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    if "tweet" not in data.columns:
        st.error("CSV must contain a column named 'tweet'.")
    else:
        data["sentiment"] = data["tweet"].apply(analyze_tweet)
        st.dataframe(data)
        st.download_button(
            "Download results",
            data.to_csv(index=False).encode("utf-8"),
            "sentiment_results.csv",
            "text/csv"
        )

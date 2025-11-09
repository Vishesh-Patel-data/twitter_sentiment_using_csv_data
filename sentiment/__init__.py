import re

import pandas as pd

from langdetect import detect

from textblob import TextBlob

import plotly.graph_objs as go

from googletrans import Translator


class Twitter:

    def __init__(self, csv_path: str) -> None:
        self.data = self.read_csv(csv_path)

    def translate_tweet(self, tweet: str):
        translator = Translator(service_urls=['translate.google.com'])
        if detect(tweet) != 'en':
            try:
                translation = translator.translate(tweet)
                return translation.text
            except Exception as e:
                print(e)
        return tweet

    def twitter_sentiment(self):
        self.data['Tweet Report'] = self.data['Tweet Report'].apply(
            lambda x: re.sub(r'[^\w\s]', '', x))
        self.data['Sentiment'] = self.data['Tweet Report'].apply(
            lambda x: TextBlob(x).sentiment.polarity)
        self.data['Sentiment'] = self.data['Sentiment'].apply(
            lambda x: 'Positive' if x > 0 else 'Negative' if x < 0 else 'Neutral')
        return self.data

    def create_sentiment_plot(self, df: pd.DataFrame):
        sentiment_counts = df.groupby('Sentiment')['Tweet ID'].count()

        fig = go.Figure(data=[go.Bar(
            x=sentiment_counts.index,
            y=sentiment_counts.values,
            marker_color=['red', 'blue', 'green']
        )])

        fig.update_layout(
            title="Sentiment Analysis",
            xaxis_title="Sentiment",
            yaxis_title="Number of Tweets"
        )

        return fig.to_html(full_html=False)

    def read_csv(self, file_path: str, record_count: int = 200) -> pd.DataFrame:
        df = pd.read_csv(file_path).sample(record_count)
        return df

import pandas as pd
import networkx as nx 
import matplotlib.pyplot as plt 
import random

from Sentiment import analysis 


tweets = pd.read_csv("trump_tweets.csv",usecols=['text'],nrows=30)
print(tweets)

tweets_analysis = []
for tweet in tweets:
    try:
        sentiment_result = analysis(tweet)[0]
        top_sentiment = max(sentiment_result, key=lambda x: x['score']) # Get the sentiment with the higher score
        tweets_analysis.append({'tweet': tweet, 'sentiment': top_sentiment['label']})
 
    except Exception as e:
        print(e)
import tweepy
import configparser
import pandas as pd
import networkx as nx 
import matplotlib.pyplot as plt 
import random 

#Put your Bearer Token in the parenthesis below
client = tweepy.Client(bearer_token="AAAAAAAAAAAAAAAAAAAAAP79lQEAAAAAutc85g%2BXFD97lkalw84lqt5yNR4%3DeqVdFZQUNecPyoDxFB562TUCuNilyCVVWUjlhjgMW788bpuIY1")


"""
If you don't understand search queries, there is an excellent introduction to it here: 
https://github.com/twitterdev/getting-started-with-the-twitter-api-v2-for-academic-research/blob/main/modules/5-how-to-write-search-queries.md
"""

# Get tweets that contain the hashtag #petday
# -is:retweet means I don't wantretweets
# lang:en is asking for the tweets to be in english
query = '#politics -is:retweet lang:en'
tweets = tweepy.Paginator(client.search_recent_tweets, query=query,
                              tweet_fields=['id', 'in_reply_to_status_id'], max_results=100).flatten(limit=1000)

for tweet in tweets:
    print(tweet.text)
    if len(tweet.context_annotations) > 0:
        print(tweet.context_annotations)

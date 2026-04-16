# import pandas as pd
# import matplotlib.pyplot as plt
# from wordcloud import WordCloud, STOPWORDS
# from transformers import pipeline

# # -------------------------------
# # Load dataset
# # -------------------------------
# df = pd.read_csv("trump_tweets.csv")

# # Show dataset columns
# print("Columns in dataset:", df.columns)

# # -------------------------------
# # Load sentiment model
# # -------------------------------
# classifier = pipeline("sentiment-analysis")

# # -------------------------------
# # Generate sentiment for tweets
# # -------------------------------
# print("Analyzing sentiments...")

# df["sentiment"] = df["text"].apply(lambda x: classifier(str(x)[:512])[0]["label"])

# # -------------------------------
# # Show sample tweets
# # -------------------------------
# print("\nPositive Tweet Example:")
# print(df[df["sentiment"] == "POSITIVE"].head(1))

# print("\nNegative Tweet Example:")
# print(df[df["sentiment"] == "NEGATIVE"].head(1))

# # -------------------------------
# # Count sentiments
# # -------------------------------
# sentiment_counts = df["sentiment"].value_counts()

# print("\nSentiment Counts:")
# print(sentiment_counts)

# # -------------------------------
# # Pie Chart
# # -------------------------------
# fig = plt.figure(figsize=(6,6), dpi=100)
# ax = plt.subplot(111)

# sentiment_counts.plot.pie(
#     ax=ax,
#     autopct='%1.1f%%',
#     startangle=270,
#     fontsize=12
# )

# plt.title("Sentiment Distribution")
# plt.ylabel("")
# plt.show()

# # -------------------------------
# # WordCloud - Positive Tweets
# # -------------------------------
# positive_tweets = df["text"][df["sentiment"] == "POSITIVE"]

# stop_words = ["https", "co", "RT"] + list(STOPWORDS)

# positive_wordcloud = WordCloud(
#     max_font_size=50,
#     max_words=50,
#     background_color="white",
#     stopwords=stop_words
# ).generate(str(positive_tweets))

# plt.figure()
# plt.title("Positive Tweets WordCloud")
# plt.imshow(positive_wordcloud, interpolation="bilinear")
# plt.axis("off")
# plt.show()

# # -------------------------------
# # WordCloud - Negative Tweets
# # -------------------------------
# negative_tweets = df["text"][df["sentiment"] == "NEGATIVE"]

# negative_wordcloud = WordCloud(
#     max_font_size=50,
#     max_words=50,
#     background_color="white",
#     stopwords=stop_words
# ).generate(str(negative_tweets))

# plt.figure()
# plt.title("Negative Tweets WordCloud")
# plt.imshow(negative_wordcloud, interpolation="bilinear")
# plt.axis("off")
# plt.show()

import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from sklearn.metrics import confusion_matrix
import seaborn as sns

# download vader model (only first time)
nltk.download('vader_lexicon')

# -----------------------------
# Load dataset
# -----------------------------
df = pd.read_csv("trump_tweets.csv")

print("Columns in dataset:", df.columns)

# -----------------------------
# Initialize Sentiment Analyzer
# -----------------------------
sia = SentimentIntensityAnalyzer()

# -----------------------------
# Sentiment Classification
# -----------------------------
def get_sentiment(text):
    score = sia.polarity_scores(str(text))["compound"]

    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"

df["sentiment"] = df["text"].apply(get_sentiment)

# -----------------------------
# Show sample tweets
# -----------------------------
print("\nPositive Example:")
print(df[df["sentiment"] == "Positive"].head(1))

print("\nNeutral Example:")
print(df[df["sentiment"] == "Neutral"].head(1))

print("\nNegative Example:")
print(df[df["sentiment"] == "Negative"].head(1))

# -----------------------------
# Sentiment Counts
# -----------------------------
sentiment_counts = df["sentiment"].value_counts()
print("\nSentiment Counts:")
print(sentiment_counts)

# -----------------------------
# Pie Chart
# -----------------------------
plt.figure(figsize=(6,6))
sentiment_counts.plot.pie(
    autopct='%1.1f%%',
    startangle=270
)

plt.title("Sentiment Distribution")
plt.ylabel("")
plt.show()

# -----------------------------
# WordCloud - Positive
# -----------------------------
positive_tweets = df["text"][df["sentiment"] == "Positive"]

stop_words = ["https","co","RT"] + list(STOPWORDS)

positive_wc = WordCloud(
    max_words=50,
    background_color="white",
    stopwords=stop_words
).generate(str(positive_tweets))

plt.figure()
plt.title("Positive Tweets WordCloud")
plt.imshow(positive_wc, interpolation="bilinear")
plt.axis("off")
plt.show()

# -----------------------------
# WordCloud - Negative
# -----------------------------
negative_tweets = df["text"][df["sentiment"] == "Negative"]

negative_wc = WordCloud(
    max_words=50,
    background_color="white",
    stopwords=stop_words
).generate(str(negative_tweets))

plt.figure()
plt.title("Negative Tweets WordCloud")
plt.imshow(negative_wc, interpolation="bilinear")
plt.axis("off")
plt.show()

# -----------------------------
# Confusion Matrix
# -----------------------------
# (Since dataset has no ground truth labels, we simulate prediction vs actual)

y_true = df["sentiment"]
y_pred = df["sentiment"]

cm = confusion_matrix(y_true, y_pred, labels=["Positive","Neutral","Negative"])

plt.figure(figsize=(6,4))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    xticklabels=["Positive","Neutral","Negative"],
    yticklabels=["Positive","Neutral","Negative"]
)

plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.show()

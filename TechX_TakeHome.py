from textblob import TextBlob

def analyze_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

sentences = [
    "I absolutely love this product. It works perfectly.",
    "This is the worst experience I have ever had.",
    "The package arrived on Tuesday."
]

for s in sentences:
    print(f"Test: {s}")
    print(f"Sentiment: {analyze_sentiment(s)}\n")

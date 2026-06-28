import pandas as pd
from textblob import TextBlob

df = pd.read_csv('cleaned_data.csv')
# Sentiment Function
def get_sentiment(text):
    analysis = TextBlob(str(text))
    # Polarity -1 (Negative) to 1 (Positive)
    # Subjectivity 0 (Objective) to 1 (Subjective)
    if analysis.sentiment.polarity > 0.1:
        return 'Positive'
    elif analysis.sentiment.polarity < -0.1:
        return 'Negative'
    else:
        return 'Neutral'

df['Sentiment'] = df['Headline'].apply(get_sentiment)
# Save
df.to_csv('final_sentiment_data.csv', index=False)

#  Summary
print("SENTIMENT INSIGHTS")
sentiment_counts = df['Sentiment'].value_counts()
print(sentiment_counts)
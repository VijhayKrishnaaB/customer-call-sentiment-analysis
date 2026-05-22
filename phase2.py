Phase II


!pip install -q textblob pandas
!python -m textblob.download_corpora
import pandas as pd
from textblob import TextBlob
from datetime import datetime
import os
call_transcript = """ Hi, I’ve contacted support six times now and nothing has improved. I'm really frustrated with the experience. """
call_id = f"call_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0.1:
        sentiment = "Positive"
    elif polarity < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, polarity

sentiment, score = analyze_sentiment(call_transcript)
csv_file = "call_sentiment_summary.csv"
if os.path.exists(csv_file):
    df = pd.read_csv(csv_file)
else:
    df = pd.DataFrame(columns=["Call ID", "Sentiment", "Score", "Transcript"])

new_entry = pd.DataFrame([{
    "Call ID": call_id,
    "Sentiment": sentiment,
    "Score": score,
    "Transcript": call_transcript.strip()
}])

df = pd.concat([df, new_entry], ignore_index=True)
df.to_csv(csv_file, index=False)

print(f"Call ID {call_id} added.")
print(f"Sentiment: {sentiment}")
print(f"Score: {score:.3f}")
print(f"Total records in sheet: {len(df)}")
Phase I


!pip install -q textblob
!python -m textblob.download_corpora
from textblob import TextBlob
sample_text = """Hello, I've been trying to get in touch for over 20 minutes. 
I'm getting frustrated because no one is responding, and this issue has been bothering me for days. The service has been horrible. 
I really hope this gets resolved soon."""

with open("sample_call.txt", "w", encoding="utf-8") as f:
    f.write(sample_text)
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
file_path = "sample_call.txt"

try:
    with open(file_path, "r", encoding="utf-8") as f:
        transcript = f.read()
        print("Transcript Loaded Successfully:\n")
except FileNotFoundError:
    transcript = ""
    print("File not found. Please check the path.")
if transcript:
    sentiment, score = analyze_sentiment(transcript)

    print("\nCall Sentiment Analysis Result:")
    print(f"Sentiment: {sentiment}")
    print(f"Sentiment Score: {score:.3f}")
else:
    print(" No transcript available to analyze.")
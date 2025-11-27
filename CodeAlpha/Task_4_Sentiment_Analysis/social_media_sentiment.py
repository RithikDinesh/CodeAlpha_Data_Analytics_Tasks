import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import nltk
from itertools import islice
from youtube_comment_downloader import YoutubeCommentDownloader
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from nrclex import NRCLex

print("Loading NLTK tools...")
nltk.download('vader_lexicon', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('brown', quiet=True)
sid = SentimentIntensityAnalyzer()

def get_youtube_data(url, limit=500):
    print(f"Downloading {limit} comments...")
    downloader = YoutubeCommentDownloader()
    comments = []
    try:
        stream = downloader.get_comments_from_url(url, sort_by=0) 
        for c in islice(stream, limit):
            comments.append(c['text'])
    except Exception:
        pass 
        
    if not comments:
        print("Error: No comments found. Please check the URL.")
        exit()
    return comments

def analyze_sentiment(comments):
    print("Performing Sentiment Analysis...")
    data = []
    keywords = ['price', 'camera', 'battery', 'design', 'screen']

    for text in comments:
        clean_text = str(text).replace('\n', ' ')
        score = sid.polarity_scores(clean_text)['compound']
        if score >= 0.05: sentiment = 'Positive'
        elif score <= -0.05: sentiment = 'Negative'
        else: sentiment = 'Neutral'

        emotion = "Neutral"
        if len(clean_text.split()) > 2:
            try: emotion = NRCLex(clean_text).top_emotions[0][0]
            except: pass
        topic = "General"
        for k in keywords:
            if k in clean_text.lower():
                topic = k.capitalize()
                break

        data.append({'Comment': clean_text, 'Sentiment': sentiment, 'Emotion': emotion, 'Topic': topic})
    return pd.DataFrame(data)

def show_results(df):
    buy_intent = df['Comment'].apply(lambda x: 'buy' in x.lower() or 'want' in x.lower()).sum()
    print(f"1. Marketing Insight: {buy_intent} users expressed intent to purchase.")
    
    top_emotion = df[df['Emotion']!='Neutral']['Emotion'].mode()[0] if not df[df['Emotion']!='Neutral'].empty else "None"
    print(f"2. Dominant Emotion: The audience mostly feels '{top_emotion}'.")

    df.to_csv("Task_4_Sentiment_Analysis\sentiment_results.csv", index=False)
    print("Data saved to 'sentiment_results.csv'.")
    plt.figure(figsize=(15, 5))
    
    plt.subplot(1, 3, 1)
    df['Sentiment'].value_counts().plot(kind='pie', autopct='%1.0f%%', colors=['#66b3ff','#ff9999','#d3d3d3'])
    plt.title("Public Opinion Overview")
    plt.ylabel('')

    plt.subplot(1, 3, 2)
    emo_df = df[df['Emotion'] != 'Neutral']
    if not emo_df.empty:
        sns.countplot(y='Emotion', data=emo_df, order=emo_df['Emotion'].value_counts().index, palette='viridis')
        plt.title("Emotional Triggers")

    plt.subplot(1, 3, 3)
    topic_df = df[df['Topic'] != 'General']
    if not topic_df.empty:
        sns.countplot(x='Topic', hue='Sentiment', data=topic_df, palette='coolwarm')
        plt.title("Product Feature Feedback")
        
    plt.tight_layout()
    plt.show()

VIDEO_URL = "https://www.youtube.com/watch?v=q0aFOxT6TNw" 

raw_data = get_youtube_data(VIDEO_URL, 150)
df_results = analyze_sentiment(raw_data)
show_results(df_results)
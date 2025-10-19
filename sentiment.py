from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk

#nltk.download('vader_lexicon')

analyzer = SentimentIntensityAnalyzer()



def analyze_sentiment(str):
    return analyzer.polarity_scores(str)['compound']


print(analyze_sentiment("This is really good!!!"))
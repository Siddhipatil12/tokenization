from sklearn.feature_extraction.text import TfidfVectorizer
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import ssl

#Standard code base for everyone
try:
    _create_unvertified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unvertified_https_context    


#download necessary nltk data
#Ensure required datasets for tokenization, stop-word removal, and sentiment analysis sre available
nltk.download("punkt")
nltk.download("stopwords")
nltk.download("vader_lexicon")

#raw review text
review_text = "The movie was absoulutely fantastic! The plot and acting were "

#Step 1: Tokenization
word_tokens = word_tokenize(review_text)
print(f"Tokens : {word_tokens}")

#Step 2: Stop word removal
stop_words = set(stopwords.words("english"))
#print(f"\n Stop words from English : {stop_words}")

filter_tokens = [word for word in word_tokens if word.lower() not in stop_words and word.isalnum()]
#print("\n Filtered Tokens (after stop word removal):", filter_tokens)

#Step 3: TF-IDF Weighting
#Example corpus with multiple reviews

corpus = {
    "The movie was absolutely fantastic! The plot and acting were top-notch.",
    "The movie was okay, but the acting could have been better.",
    "I did not like the movie. The plot was too slow."
}


#initialise this class i.e TfidVectorizer
vectorizer = TfidfVectorizer()

#train model and store intfidf_matrix 
tfidf_matrix = vectorizer.fit_transform(corpus)
feature_names = vectorizer.get_feature_names_out()

#create a dictionary , create feature name from i to tfidf_matrixfrom 0 to i and for i in range of length of feature_names
tfidf_dict = {feature_names[i]: tfidf_matrix[0, i] for i in range(len(feature_names))}
#print("TF-IDF Weights for the first review:", tfidf_dict)

#Step 4: Sentiment Detection
sAnalyser = SentimentIntensityAnalyzer()
sentiment_scores = sAnalyser.polarity_scores(review_text)
print("Sentiment Scores", sentiment_scores)

# Final Sentiment
if sentiment_scores['compound'] > 0:
   sentiment = "Positive"
elif sentiment_scores['compound'] < 0:
    sentiment = "Negative"
else: 
    sentiment = "Neutral"

print("Overall Sentiment:", sentiment)            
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
print(f"\n Stop words from English : {stop_words}")

filter_tokens = [word for word in word_tokens if word.lower() not in stop_words and word.isalnum()]
print("\n Filtered Tokens (after stop word removal):", filter_tokens)

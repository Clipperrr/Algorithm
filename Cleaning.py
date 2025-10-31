import pandas as pd
import re
import spacy
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

# nltk.download('punkt') # stemming
# nltk.download('punkt_tab') # tokenization
# nltk.download('stopwords') # stopword
df = pd.read_csv('AI/movie_data.csv', encoding='utf-8')
nlp = spacy.load('en_core_web_sm')
pd.set_option('display.max_columns', None)
stop_words = set(stopwords.words('english'))


def remove_punctuations(t):
    # Remove all non-English characters and punctuations, no \w, cause there would be _ in this region
    return re.sub(r'[^A-Za-z0-9\s]', '', t)


def remove_pii(text):
    doc = nlp(text)
    # 使用4个线程
    non_pii_tokens = [token.text if not token.ent_type_ else "" for token in doc]
    return ' '.join(non_pii_tokens)


def lowercasing(t):
    return t.lower() # embedded lowercasing function of string type in python


def stemming(t):
    stemmer = PorterStemmer()
    words = word_tokenize(t)
    stemmed_words = [stemmer.stem(word) for word in words] # stem words in the sentence one by one
    return ' ' .join(stemmed_words)


def remove_stopwords(t):
    words = word_tokenize(t)
    removed_words = [word for word in words if word not in stop_words]
    return ' '.join(removed_words)


def TextualCleaningPipeline(df):
    temp = df
    temp['textual_cleaned'] = temp['review'].apply(remove_punctuations)\
                                            .apply(lowercasing)\
                                            .apply(remove_pii)\
                                            .apply(stemming)\
                                            .apply(remove_stopwords)
    return temp


df = TextualCleaningPipeline(df)
df.to_csv('movie_data_cleaned.csv', # output file path
          encoding='utf-8', # encoding
          index=False) # no index column involved
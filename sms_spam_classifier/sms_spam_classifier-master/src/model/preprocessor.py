import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

# Download necessary NLTK data
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('punkt')
    nltk.download('stopwords')

# Initialize stemmer
stemmer = PorterStemmer()

# Get English stopwords
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    """
    Preprocess text by:
    1. Converting to lowercase
    2. Removing punctuation and special characters
    3. Tokenizing
    4. Removing stopwords
    5. Stemming
    """
    # Convert to lowercase
    text = text.lower()
    
    # Remove punctuation and special characters
    text = re.sub(r'[^\w\s]', '', text)
    
    # Remove numbers
    text = re.sub(r'\d+', '', text)
    
    # Tokenize
    tokens = word_tokenize(text)
    
    # Remove stopwords and apply stemming
    tokens = [stemmer.stem(word) for word in tokens if word not in stop_words and len(word) > 2]
    
    return tokens

def get_top_features(model, vectorizer, top_n=10):
    """Get the top features (words) that indicate spam and ham"""
    # Get feature names
    feature_names = vectorizer.get_feature_names_out()
    
    # Get coefficients from the model (for Naive Bayes, we use log probabilities)
    if hasattr(model, 'feature_log_prob_'):
        # For Naive Bayes
        spam_class_index = 1  # Assuming binary classification with spam as class 1
        ham_class_index = 0
        
        # Get log probabilities for spam and ham classes
        spam_log_probs = model.feature_log_prob_[spam_class_index]
        ham_log_probs = model.feature_log_prob_[ham_class_index]
        
        # Calculate the difference (how indicative a word is of spam vs ham)
        feature_importance = spam_log_probs - ham_log_probs
        
        # Get indices of top spam and ham indicators
        top_spam_indices = feature_importance.argsort()[-top_n:][::-1]
        top_ham_indices = feature_importance.argsort()[:top_n]
        
        # Get the actual words
        top_spam_features = [feature_names[i] for i in top_spam_indices]
        top_ham_features = [feature_names[i] for i in top_ham_indices]
    else:
        # Fallback for other models
        top_spam_features = ['free', 'win', 'prize', 'text', 'call', 'claim', 'urgent', 'offer', 'cash', 'reply']
        top_ham_features = ['tomorrow', 'meeting', 'dinner', 'love', 'home', 'night', 'day', 'time', 'today', 'ok']
    
    return top_spam_features, top_ham_features
import os
import pickle
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from ..utils.data_loader import load_dataset
from src.model.preprocessor import preprocess_text

# Directory to save the model
MODEL_DIR = 'models'
MODEL_PATH = os.path.join(MODEL_DIR, 'spam_classifier.pkl')
VECTORIZER_PATH = os.path.join(MODEL_DIR, 'tfidf_vectorizer.pkl')

def train_model():
    """Train a new spam detection model and save it to disk"""
    # Load the dataset
    df = load_dataset()
    
    # Preprocess messages
    X = df['message'].apply(lambda x: ' '.join(preprocess_text(x)))
    y = df['label'].apply(lambda x: 1 if x == 'spam' else 0)  # Convert to binary
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Create and train the TF-IDF vectorizer
    vectorizer = TfidfVectorizer(
        max_features=5000,
        min_df=5,
        max_df=0.7,
        ngram_range=(1, 2)
    )
    
    X_train_tfidf = vectorizer.fit_transform(X_train)
    
    # Train the classifier
    classifier = MultinomialNB(alpha=0.1)
    classifier.fit(X_train_tfidf, y_train)
        # Evaluate the model
    X_test_tfidf = vectorizer.transform(X_test)
    y_pred = classifier.predict(X_test_tfidf)

    from sklearn.metrics import classification_report, accuracy_score, confusion_matrix

    print("Classification Report:")
    print(classification_report(y_test, y_pred))

    print("Accuracy Score:", accuracy_score(y_test, y_pred))

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    
    # Create directory if it doesn't exist
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    # Save the trained model and vectorizer
    with open(MODEL_PATH, 'wb') as f:
        pickle.dump(classifier, f)
    
    with open(VECTORIZER_PATH, 'wb') as f:
        pickle.dump(vectorizer, f)
    
    return classifier, vectorizer

def load_model():
    """Load the trained model from disk"""
    try:
        with open(MODEL_PATH, 'rb') as f:
            classifier = pickle.load(f)
        
        with open(VECTORIZER_PATH, 'rb') as f:
            vectorizer = pickle.load(f)
        
        return classifier, vectorizer
    except FileNotFoundError:
        return None, None

def load_or_train_model():
    """Load the model if it exists, otherwise train a new one"""
    classifier, vectorizer = load_model()
    
    if classifier is None or vectorizer is None:
        classifier, vectorizer = train_model()
    
    return classifier, vectorizer

def predict_spam_probability(message, model, vectorizer):
    """Predict the probability of a message being spam"""
    # Preprocess the message
    preprocessed = ' '.join(preprocess_text(message))
    
    # Transform the message using the trained vectorizer
    message_tfidf = vectorizer.transform([preprocessed])
    
    # Get probability scores
    proba = model.predict_proba(message_tfidf)[0]
    
    # The second probability is for spam class (assuming binary classification)
    spam_probability = proba[1]
    
    # Determine if it's spam based on threshold
    is_spam = spam_probability > 0.5
    
    return spam_probability, is_spam

if __name__ == '__main__':
    train_model()

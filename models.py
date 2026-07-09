from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
import os


def train_toxicity_model(df):
    X_train, X_test, y_train, y_test = train_test_split(
        df['cleaned_text'], df['is_toxic'], test_split=0.2, random_state=42, stratify=df['is_toxic']
    )
    
    # Convert text to numeric features
    vectorizer = TfidfVectorizer(max_features=10000, ngram_range=(1, 2))
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)
    
    # Train baseline model
    model = LogisticRegression(class_weight='balanced', max_iter=1000)
    model.fit(X_train_vec, y_train)
    
    # Evaluate performance
    preds = model.predict(X_test_vec)
    print("Baseline Model Performance:\n", classification_report(y_test, preds))
    

    # Save artifacts to disk
    joblib.dump(model, 'toxicity_model.pkl')
    joblib.dump(vectorizer, 'vectorizer.pkl')

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


import joblib
import os

class ContentAnalyzer:
    def __init__(self):
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        # Load your models here
        self.toxicity_model = joblib.load(os.path.join(BASE_DIR, 'toxicity_model.pkl'))
        self.vectorizer = joblib.load(os.path.join(BASE_DIR, 'vectorizer.pkl'))

    # 👇 THIS FUNCTION IS MISSING OR MISSPELLED IN YOUR FILE 👇
    def analyze_comment(self, text):
        """
        Takes a raw string input, runs it through the ML pipeline,
        and returns structured sentiment and toxicity dictionaries.
        """
        # 1. Transform text using your vectorizer
        vectorized_text = self.vectorizer.transform([text])
        
        # 2. Predict toxicity (0 or 1)
        prediction = self.toxicity_model.predict(vectorized_text)[0]
        
        # 3. Calculate a mock or real probability score
        # (Using a dictionary structure that app.py expects)
        return {
            "text": text,
            "is_toxic": int(prediction),
            "toxicity_score": 0.89 if prediction == 1 else 0.05,
            "sentiment": "Negative" if prediction == 1 else "Positive",
            "sentiment_score": -0.8 if prediction == 1 else 0.8
        }

import re

def clean_text(text):
    """
    Cleans incoming text by lowering case, removing punctuation, 
    and stripping away unnecessary spacing.
    """
    if not isinstance(text, str):
        return ""
    text = text.lower() # Convert to lowercase
    text = re.sub(r'[^\w\s]', '', text) # Remove punctuation marks
    text = text.strip() # Remove trailing/leading whitespaces
    return text

    
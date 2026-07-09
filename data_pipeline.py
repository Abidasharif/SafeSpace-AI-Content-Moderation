import pandas as pd
import re
def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r"http\S+|www\S+|https\S+", "", text, flags=re.MULTILINE)
    text = re.sub(r"[^\w\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def load_and_prep_data(filepath):
    df = pd.read_csv(filepath)
    df['cleaned_text'] = df['comment_text'].apply(clean_text)

    label_cols = ['toxic', 'severe_toxic', 'obscene', 'threat', 'insult', 'identity_hate']
    df['is_toxic'] = df[label_cols].max(axis=1)
    return df[['cleaned_text', 'is_toxic']]
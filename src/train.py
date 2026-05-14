import pandas as pd
import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report
from preprocess import clean_text

def train_model():
    # Define file paths relative to this script
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    train_path = os.path.join(base_dir, 'dataset', 'train.csv')
    test_path = os.path.join(base_dir, 'dataset', 'test.csv')
    model_dir = os.path.join(base_dir, 'models')
    model_path = os.path.join(model_dir, 'classifier.pkl')
    
    # Load dataset
    print("Loading datasets...")
    train_df = pd.read_csv(train_path)
    test_df = pd.read_csv(test_path)
    
    # Preprocess text
    print("Preprocessing text...")
    train_df['clean_query'] = train_df['query'].apply(clean_text)
    test_df['clean_query'] = test_df['query'].apply(clean_text)
    
    # Initialize the model pipeline
    # We use TfidfVectorizer for feature extraction and Multinomial Naive Bayes for classification
    pipeline = Pipeline([
        ('tfidf', TfidfVectorizer()),
        ('clf', MultinomialNB())
    ])
    
    # Train the model
    print("Training model...")
    X_train = train_df['clean_query']
    y_train = train_df['category']
    pipeline.fit(X_train, y_train)
    
    # Evaluate model
    print("Evaluating model...")
    X_test = test_df['clean_query']
    y_test = test_df['category']
    y_pred = pipeline.predict(X_test)
    
    accuracy = accuracy_score(y_test, y_pred)
    print(f"\nModel Accuracy: {accuracy * 100:.2f}%\n")
    print("Classification Report:")
    print(classification_report(y_test, y_pred))
    
    # Save the model
    if not os.path.exists(model_dir):
        os.makedirs(model_dir)
        
    with open(model_path, 'wb') as f:
        pickle.dump(pipeline, f)
    
    print(f"Model saved successfully at {model_path}")

if __name__ == "__main__":
    train_model()

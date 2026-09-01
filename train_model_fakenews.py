import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Load dataset
df = pd.read_csv('news.csv')
df.columns = ['id', 'title', 'text', 'label']

# Extract features and labels
labels = df['label']
X = df['text']
y = labels

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Initialize TfidfVectorizer
tfidf_vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)

# Fit and transform the train set, transform the test set
tfidf_train = tfidf_vectorizer.fit_transform(X_train) 
tfidf_test = tfidf_vectorizer.transform(X_test)

# Initialize a PassiveAggressiveClassifier
pac = PassiveAggressiveClassifier(max_iter=50)
pac.fit(tfidf_train, y_train)

# Make predictions and calculate accuracy
y_pred = pac.predict(tfidf_test)
accuracy = accuracy_score(y_test, y_pred)

# Print accuracy
print(f"Accuracy: {accuracy:.2f}")

# Display the confusion matrix
conf_matrix = confusion_matrix(y_test, y_pred, labels=['FAKE', 'REAL'])
print("\nConfusion Matrix:")
print(conf_matrix)

# Save the vectorizer
with open('tfid.pickle', 'wb') as f:
    pickle.dump(tfidf_vectorizer, f)
    print("TFIDF Vectorizer saved as 'tfid.pickle'")

# Save the model
with open('model_fakenews.pickle', 'wb') as f:
    pickle.dump(pac, f)
    print("PassiveAggressiveClassifier model saved as 'model_fakenews.pickle'")
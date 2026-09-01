# Rumour Source Identification From Social Network

A Machine Learning based web application that detects whether a given news statement is **Real or Fake**.

## 📌 Project Overview

This project uses Machine Learning and Natural Language Processing (NLP) techniques to analyze news text and predict whether the given news is real or fake.

The application is developed using Flask and provides a simple web interface where users can enter news and get a prediction.

## 🚀 Features

- Real or Fake News Detection
- Text preprocessing
- TF-IDF based text vectorization
- Passive Aggressive Classifier
- Flask web application
- Simple and user-friendly interface
- Real-time prediction

## 🛠️ Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- HTML
- CSS
- Machine Learning
- Natural Language Processing (NLP)

## 🧠 Algorithm Used

### Passive Aggressive Classifier

Used for training the machine learning model and classifying news as Real or Fake.

### TF-IDF Vectorizer

Used to convert news text into numerical features that can be processed by the machine learning model.

## 📂 Project Structure

```text
├── app.py
├── train_model_fakenews.py
├── model_fakenews.pickle
├── tfid.pickle
├── news.csv
├── templates/
│   └── index.html
├── static/
│   └── Screenshots/
├── LICENSE
└── README.md

## 📸 Screenshots

### News Input

![News Output](static/Screenshots/news.png)

### Prediction Output

![Prediction Output](static/Screenshots/predict.png)

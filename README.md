# Phishing URL Detection System

A machine learning-based web application that
classifies URLs as phishing or legitimate.

## Technologies Used

- Python
- Flask
- HTML
- Pandas
- Scikit-learn
- Random Forest Classifier
- Joblib

## Features

- URL feature extraction
- Machine learning-based URL classification
- Random Forest model training
- Flask-based web interface
- Phishing warning and prediction results

## Installation and Usage

Install dependencies:

```bash
pip install -r requirements.txt
```

Train the model:

```bash
cd dataset
python train_model.py
```

Run the application:

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.



This is an educational prototype trained using
a small dataset of 20 URLs. It is not intended
for production-level security decisions.
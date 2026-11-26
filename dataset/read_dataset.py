import pandas as pd
from feature_extraction import extract_features

df = pd.read_csv("sample-url.csv")

for index, row in df.iterrows():
    url = row["url"]
    features = extract_features(url)
    print(url)
    print(features)
import pandas as pd
from sklearn.preprocessing import LabelEncoder

def preprocess(path):
    df = pd.read_csv(path)
    df = df.dropna()
    for col in df.columns:

        if df[col].dtype == "object":

            try:

                df[col] = LabelEncoder().fit_transform(df[col].astype(str))

            except:
                pass

    return df
path="data/mqttteeb.csv"
df=preprocess(path)
print(df.head())
print(df.tail())

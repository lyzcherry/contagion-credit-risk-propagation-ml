import pandas as pd

def preprocess(df):
    X = df[["assets","liabilities","leverage","exposure"]]
    y = df["distress"]
    return X, y

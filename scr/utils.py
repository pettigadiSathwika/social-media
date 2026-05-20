import pandas as pd

def load_data():
    df = pd.read_csv("data/twitter_training.csv")
    return df
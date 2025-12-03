import pandas as pd

def load_data(path="data/data_wisata.csv"):
    return pd.read_csv(path)

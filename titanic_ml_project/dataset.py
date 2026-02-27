import pandas as pd

def load_data():

    # Path to dataset
    path = "data/raw/titanic.csv"

    # Read CSV file
    df = pd.read_csv(path)

    return df
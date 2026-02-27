import pandas as pd

def preprocess_data(df):

    print("Starting preprocessing...")

    # Select useful columns
    df = df[['Pclass', 'Sex', 'Age', 'Fare', 'Survived']].copy()

    # Fill missing Age values
    df['Age'] = df['Age'].fillna(df['Age'].mean())

    # Convert Sex column to numeric
    df['Sex'] = df['Sex'].replace({'male': 0, 'female': 1})

    print("Preprocessing completed")

    return df
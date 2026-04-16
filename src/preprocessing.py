import pandas as pd

def preprocess(df):
    # Convert date to datetime
    df['date'] = pd.to_datetime(df['date'])

    # Create year column ✅ FIX
    df['year'] = df['date'].dt.year

    # Optional: month (useful later)
    df['month'] = df['date'].dt.month

    # Drop missing values
    df = df.dropna()

    return df
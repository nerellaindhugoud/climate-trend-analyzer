def trend_analysis(df):
    return df.groupby('year')['temperature'].mean()
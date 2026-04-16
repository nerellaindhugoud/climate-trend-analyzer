import pandas as pd
import numpy as np

def generate_climate_data():
    dates = pd.date_range(start="2015-01-01", end="2023-12-31", freq='D')
    n = len(dates)

    np.random.seed(42)

    # Seasonal temperature
    day_of_year = dates.dayofyear
    seasonal = 10 * np.sin(2 * np.pi * day_of_year / 365)

    # Warming trend
    trend = 0.02 * (dates.year - 2015)

    noise = np.random.normal(0, 2, n)

    temperature = 25 + seasonal + trend + noise

    # Rainfall
    rainfall = []
    for d in dates:
        if 6 <= d.month <= 9:
            rain = np.random.uniform(5, 20)
        else:
            rain = np.random.uniform(0, 5)
        rainfall.append(rain)

    # Humidity
    humidity = 60 + 20 * np.sin(2 * np.pi * day_of_year / 365)

    df = pd.DataFrame({
        "date": dates,
        "temperature": temperature,
        "rainfall": rainfall,
        "humidity": humidity
    })

    return df


if __name__ == "__main__":
    df = generate_climate_data()
    df.to_csv("data/climate_data.csv", index=False)

    print("✅ Dataset created successfully!")
    print(df.head())
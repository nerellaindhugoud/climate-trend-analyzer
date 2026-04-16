import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
import os

def forecast(df):
    model = ARIMA(df['temperature'], order=(1,1,1))
    model_fit = model.fit()

    forecast_values = model_fit.forecast(steps=30)
    return forecast_values


def plot_forecast(df, forecast_values):
    os.makedirs("outputs/plots", exist_ok=True)

    plt.figure()
    plt.plot(df['temperature'], label="Actual")

    plt.plot(range(len(df), len(df)+30),
             forecast_values,
             label="Forecast")

    plt.title("Temperature Forecast")
    plt.legend()

    plt.savefig("outputs/plots/forecast.png")
    plt.close()
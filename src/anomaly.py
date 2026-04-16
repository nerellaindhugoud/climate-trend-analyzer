import pandas as pd
import matplotlib.pyplot as plt
import os

def detect_anomalies(df):
    mean = df['temperature'].mean()
    std = df['temperature'].std()

    df['anomaly'] = df['temperature'] > (mean + 2*std)
    return df


def plot_anomalies(df):
    os.makedirs("outputs/plots", exist_ok=True)

    plt.figure()
    plt.plot(df['date'], df['temperature'], label="Temperature")

    # Highlight anomalies
    plt.scatter(df[df['anomaly']]['date'],
                df[df['anomaly']]['temperature'],
                label="Anomalies")

    plt.title("Anomaly Detection")
    plt.xlabel("Date")
    plt.ylabel("Temperature")
    plt.legend()

    plt.savefig("outputs/plots/anomaly.png")
    plt.close()
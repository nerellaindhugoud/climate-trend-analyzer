import matplotlib.pyplot as plt
import os

def plot_temp(df):
    # ✅ Create folder automatically
    os.makedirs("outputs/plots", exist_ok=True)

    plt.figure()
    plt.plot(df['date'], df['temperature'])
    plt.title("Temperature Trend")
    plt.xlabel("Date")
    plt.ylabel("Temperature")

    plt.savefig("outputs/plots/temp.png")
    plt.close()
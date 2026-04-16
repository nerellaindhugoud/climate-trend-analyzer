from src.data_loader import load_data
from src.preprocessing import preprocess
from src.analysis import trend_analysis
from src.anomaly import detect_anomalies, plot_anomalies
from src.forecast import forecast, plot_forecast
from src.visualization import plot_temp

df = load_data("data/climate_data.csv")
df = preprocess(df)

# Trend
trend = trend_analysis(df)

# Anomaly
df = detect_anomalies(df)
plot_anomalies(df)

# Forecast
future = forecast(df)
plot_forecast(df, future)

# Trend plot
plot_temp(df)

print("✅ Project Executed Successfully")
"""
feature_engineering.py
Generates temporal, cyclical, autoregressive lag, and rolling statistics.
"""

import pandas as pd
import numpy as np

def engineer_features(df):
    data = df.copy()
    
    # Target: 10 minutes ahead
    data['target_next_10m'] = data['Appliances'].shift(-1)
    data['forecast_time'] = data.index.shift(1, freq='10min')
    
    # Calendar features aligned to forecast_time
    fc = data['forecast_time']
    data['hour'] = fc.dt.hour
    data['day_of_week'] = fc.dt.dayofweek
    data['month'] = fc.dt.month
    data['is_weekend'] = data['day_of_week'].isin([5, 6]).astype(int)
    data['is_peak_hours'] = data['hour'].isin([7, 8, 9, 17, 18, 19, 20, 21]).astype(int)
    
    # Cyclical trigonometric projections
    data['hour_sin'] = np.sin(2 * np.pi * data['hour'] / 24)
    data['hour_cos'] = np.cos(2 * np.pi * data['hour'] / 24)
    data['day_sin'] = np.sin(2 * np.pi * data['day_of_week'] / 7)
    data['day_cos'] = np.cos(2 * np.pi * data['day_of_week'] / 7)
    
    # Autoregressive historical lags
    data['appliances_lag_10m'] = data['Appliances']
    data['appliances_lag_20m'] = data['Appliances'].shift(1)
    data['appliances_lag_30m'] = data['Appliances'].shift(2)
    data['appliances_lag_1h']  = data['Appliances'].shift(5)
    data['appliances_lag_2h']  = data['Appliances'].shift(11)
    data['appliances_lag_24h'] = data['Appliances'].shift(143)
    
    # Shifted rolling window statistics (zero leakage)
    app_shifted = data['Appliances'].shift(1)
    data['appliances_roll_mean_1h'] = app_shifted.rolling(window=6).mean()
    data['appliances_roll_std_1h']  = app_shifted.rolling(window=6).std()
    data['appliances_roll_mean_3h'] = app_shifted.rolling(window=18).mean()
    data['appliances_roll_std_3h']  = app_shifted.rolling(window=18).std()
    
    # Drop rows with NaN from shifting/rolling
    data = data.dropna().copy()
    return data

# The 15 Winning Features determined by Method A (Top Correlation)
SELECTED_FEATURES = [
    "Appliances",
    "appliances_lag_10m",
    "appliances_roll_mean_1h",
    "appliances_roll_std_3h",
    "appliances_roll_mean_3h",
    "appliances_roll_std_1h",
    "appliances_lag_20m",
    "appliances_lag_30m",
    "appliances_lag_2h",
    "appliances_lag_1h",
    "hour_sin",
    "hour",
    "hour_cos",
    "lights",
    "is_peak_hours"
]

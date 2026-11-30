"""
data_preprocessing.py
Preprocesses the UCI Appliances Energy Prediction dataset with zero data leakage.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

def load_and_clean_data(raw_csv_path):
    df = pd.read_csv(raw_csv_path, parse_dates=['date']).sort_values('date')
    df = df.set_index('date')
    # Defensive interpolation (dataset contains 0 nulls)
    df = df.interpolate(method='time').bfill().ffill()
    return df

def get_chronological_splits(df, target_col='target_next_10m', train_ratio=0.70, val_ratio=0.10):
    n = len(df)
    n_train = int(n * train_ratio)
    n_val = int(n * val_ratio)
    
    train_end = df.index[n_train - 1]
    val_end = df.index[n_train + n_val - 1]
    
    train_df = df[df.index <= train_end].copy()
    val_df = df[(df.index > train_end) & (df.index <= val_end)].copy()
    test_df = df[df.index > val_end].copy()
    
    return train_df, val_df, test_df

def scale_features(train_df, val_df, test_df, feature_cols, target_col):
    x_scaler = StandardScaler()
    y_scaler = StandardScaler()
    
    # Fit strictly on train
    X_train_scaled = x_scaler.fit_transform(train_df[feature_cols])
    X_val_scaled = x_scaler.transform(val_df[feature_cols])
    X_test_scaled = x_scaler.transform(test_df[feature_cols])
    
    y_train_scaled = y_scaler.fit_transform(train_df[[target_col]]).flatten()
    y_val_scaled = y_scaler.transform(val_df[[target_col]]).flatten()
    y_test_scaled = y_scaler.transform(test_df[[target_col]]).flatten()
    
    return (X_train_scaled, y_train_scaled), (X_val_scaled, y_val_scaled), (X_test_scaled, y_test_scaled), x_scaler, y_scaler

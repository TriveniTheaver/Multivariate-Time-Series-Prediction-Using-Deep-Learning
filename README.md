# Multivariate Time-Series Forecasting: Appliance Energy Prediction

[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![PyTorch 2.6](https://img.shields.io/badge/PyTorch-2.6-orange.svg)](https://pytorch.org/)
[![Scikit-Learn 1.6](https://img.shields.io/badge/Scikit--Learn-1.6-green.svg)](https://scikit-learn.org/)

An enterprise-grade deep learning solution for 10-minute ahead residential appliance energy consumption forecasting using the UCI Appliances Energy Prediction dataset (Candanedo et al., 2017).

---

## 📌 Project Overview
- **Forecasting Objective**: Rolling one-step-ahead prediction ($y_{t+1}$) of appliance energy consumption (`target_next_10m`) using a 60-minute historical lookback context ($L=6$ timesteps).
- **Partitioning Protocol (Strict Zero-Leakage)**:
  - **70% Training**: 13,664 sequences (Jan 12 to Apr 16, 2016)
  - **10% Validation**: 1,974 sequences (Apr 16 to Apr 30, 2016) — *Exclusively for feature selection and hyperparameter tuning*
  - **20% Locked Testing**: 3,947 sequences (Apr 30 to May 27, 2016) — *Single-pass post-optimization evaluation*

---

## 🏆 Best Model Results (Test Partition, N = 3,947)

| Model Architecture | Test MAE (Wh) | Test RMSE (Wh) | Test $R^2$ Score | Test MAPE (%) |
| :--- | :---: | :---: | :---: | :---: |
| **PyTorch LSTM (Best)** | **25.41** | **57.13** | **0.6063** | **22.43%** |
| PyTorch CNN-LSTM | 26.00 | 57.22 | 0.6050 | 23.49% |
| PyTorch GRU | 26.38 | 57.58 | 0.5999 | 24.56% |
| Random Forest Regressor | 25.90 | 59.02 | 0.5797 | 23.42% |
| Ridge Regression (Baseline) | 27.49 | 59.78 | 0.5689 | 25.54% |

---

## 📂 Repository Structure

```text
ai_assessment/
├── data/
│   ├── raw/
│   │   └── energy_data_set.csv               # Raw UCI sensor telemetry
│   └── processed/
│       └── featured_energy_data.csv          # Feature-engineered dataset (15 selected features)
├── notebooks/
│   ├── 01_EDA_Preprocessing.ipynb            # Step 1: Exploratory analysis & clean splits
│   ├── 02_FeatureEngineering_Baselines.ipynb # Step 2: Temporal lags & feature selection
│   ├── 03_ModelDevelopment.ipynb             # Step 3: PyTorch LSTM, GRU, CNN-LSTM training
│   ├── 04_ModelEvaluation.ipynb              # Step 4: Test set evaluation & residuals
│   └── 05_ModelOptimization.ipynb            # Step 5: 8-config grid search & re-evaluation
├── src/
│   ├── data_preprocessing.py                 # Split & scaling utilities (zero leakage)
│   ├── feature_engineering.py                # Lags, rolling stats, cyclical encoding
│   ├── model.py                              # PyTorch LSTM, GRU, CNN-LSTM classes
│   └── train.py                              # Training engine with Early Stopping
├── models/
│   ├── optimized_best_model.pt               # Final champion PyTorch LSTM checkpoint
│   ├── lstm_model.pt                         # Baseline LSTM checkpoint
│   ├── gru_model.pt                          # Baseline GRU checkpoint
│   ├── cnn_lstm_model.pt                     # Baseline CNN-LSTM checkpoint
│   ├── baseline_random_forest.joblib         # Scikit-learn Random Forest model
│   ├── x_scaler.joblib & y_scaler.joblib     # Training-fitted StandardScalers
│   └── feature_columns.joblib                # 15 selected feature names
├── reports/
│   ├── figures/                                          # Diagnostic plots (plot_01 to plot_17)
│   ├── Appliance_Energy_Prediction_Technical_Report.pdf  # Final 10-section technical report
│   ├── final_test_metrics.csv                            # Part 4 benchmark metrics
│   ├── test_predictions.csv                              # Single-pass test inferences
│   ├── hyperparameter_tuning_results.csv                 # Part 5 grid search leaderboard
│   └── post_optimization_comparison.csv                  # Before vs. After test comparison
├── requirements.txt                                      # Python dependencies
└── README.md                                             # Technical documentation
```

---

## 💡 Code Architecture: Dual-Format Delivery (`notebooks/` + `src/`)

This repository deliberately provides both interactive Jupyter Notebooks and modular Python source modules to satisfy enterprise machine learning engineering standards:

- **For Notebook-Oriented Reviewers**: Open `notebooks/01_...` through `05_...` in Jupyter or VS Code to inspect markdown narratives, mathematical equations, cell outputs, loss trajectories, and diagnostic charts—fully pre-rendered without requiring a fresh run.
- **For Software Engineering & Production Reviewers**: Inspect `src/` to review clean, decoupled Python modules (`data_preprocessing.py`, `feature_engineering.py`, `model.py`, `train.py`) featuring modular functions, typed signatures, and production-grade PyTorch classes (`LSTMModel`, `EnergyDataset`, `train_model`).

This dual structure satisfies both interactive research exploration and modular deployment requirements.

---

## 🚀 Quickstart & Setup

1. **Clone & Create Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Execution Options (Choose Either Method)**:

   * **Option 1 — Interactive Notebooks (`notebooks/`)**:
     Open Jupyter or VS Code and run the numbered notebooks sequentially from `01` to `05`:
     * `notebooks/01_EDA_Preprocessing.ipynb`
     * `notebooks/02_FeatureEngineering_Baselines.ipynb`
     * `notebooks/03_ModelDevelopment.ipynb`
     * `notebooks/04_ModelEvaluation.ipynb`
     * `notebooks/05_ModelOptimization.ipynb`

   * **Option 2 — Modular Python Source Files (`src/`)**:
     If you prefer working with standalone Python files, all decoupled modules are available inside the `src/` folder to open, inspect, or run:
     * `src/data_preprocessing.py` — Data loading, cleaning, and chronological scaling
     * `src/feature_engineering.py` — Autoregressive lags, rolling statistics, and feature selection
     * `src/model.py` — PyTorch dataset tensors and deep learning model architectures
     * `src/train.py` — Model training loop, early stopping, and metric evaluation routines


---



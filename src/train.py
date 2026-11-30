"""
train.py
Training engine with Early Stopping, checkpointing, and evaluation.
"""

import torch
import torch.nn as nn
import numpy as np
import copy
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

def train_model(model, train_loader, val_loader, epochs=25, lr=0.001, patience=5, device="cpu"):
    model.to(device)
    criterion = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    
    best_val_loss = float("inf")
    patience_counter = 0
    best_weights = None
    best_epoch = 0
    history = {"train_loss": [], "val_loss": []}
    
    for epoch in range(1, epochs + 1):
        # Training
        model.train()
        train_loss = 0.0
        for X_batch, y_batch in train_loader:
            X_batch, y_batch = X_batch.to(device), y_batch.to(device)
            optimizer.zero_grad()
            preds = model(X_batch)
            loss = criterion(preds, y_batch)
            loss.backward()
            optimizer.step()
            train_loss += loss.item() * len(X_batch)
        train_loss /= len(train_loader.dataset)
        history["train_loss"].append(train_loss)
        
        # Validation
        model.eval()
        val_loss = 0.0
        with torch.no_grad():
            for X_batch, y_batch in val_loader:
                X_batch, y_batch = X_batch.to(device), y_batch.to(device)
                preds = model(X_batch)
                loss = criterion(preds, y_batch)
                val_loss += loss.item() * len(X_batch)
        val_loss /= len(val_loader.dataset)
        history["val_loss"].append(val_loss)
        
        # Early Stopping with deepcopy
        if val_loss < best_val_loss - 1e-5:
            best_val_loss = val_loss
            patience_counter = 0
            best_weights = copy.deepcopy(model.state_dict())
            best_epoch = epoch
        else:
            patience_counter += 1
            
        if patience_counter >= patience:
            break
            
    model.load_state_dict(best_weights)
    return model, history, best_epoch

def evaluate_model(model, loader, y_scaler, y_true_orig, device="cpu"):
    model.eval()
    preds_scaled = []
    with torch.no_grad():
        for X_b, _ in loader:
            out = model(X_b.to(device))
            preds_scaled.extend(out.cpu().numpy().flatten())
            
    preds_wh = y_scaler.inverse_transform(np.array(preds_scaled).reshape(-1, 1)).flatten()
    mae  = mean_absolute_error(y_true_orig, preds_wh)
    rmse = np.sqrt(mean_squared_error(y_true_orig, preds_wh))
    r2   = r2_score(y_true_orig, preds_wh)
    mape = np.mean(np.abs((y_true_orig - preds_wh) / np.maximum(y_true_orig, 1.0))) * 100
    
    return {"MAE": mae, "RMSE": rmse, "R2": r2, "MAPE": mape, "predictions": preds_wh}

#!/usr/bin/env python3
"""
Training script for simplified nanoparticle toxicity prediction model
Uses only 4 features: Size_nm, BandGap, ZetaPotential, Concentration_mM
"""

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error

def create_synthetic_dataset(n_samples=1000):
    """Create synthetic dataset with 4 features"""
    
    print("🧪 Creating synthetic dataset...")
    
    np.random.seed(42)
    
    # Generate realistic feature ranges
    data = {
        'Size_nm': np.random.uniform(1, 100, n_samples),
        'BandGap': np.random.uniform(0.5, 5.0, n_samples),
        'ZetaPotential': np.random.uniform(-50, 50, n_samples),
        'Concentration_mM': np.random.uniform(0.01, 10.0, n_samples)
    }
    
    # Create synthetic toxicity scores (0-10 scale)
    # Higher toxicity for smaller particles, higher concentration, etc.
    toxicity_base = (
        -0.15 * data['Size_nm'] +  # Smaller particles more toxic
        0.25 * data['Concentration_mM'] +  # Higher concentration more toxic
        0.12 * abs(data['ZetaPotential']) +  # Higher absolute zeta potential more toxic
        0.08 * data['BandGap'] +  # Higher band gap slightly more toxic
        np.random.normal(0, 1.2, n_samples)  # Add some noise
    )
    
    # Normalize to 0-10 range and add some realistic constraints
    toxicity_scores = np.clip(toxicity_base, 0, 10)
    
    # Create DataFrame
    df = pd.DataFrame(data)
    df['Lifespan_Score'] = toxicity_scores
    
    return df

def train_model():
    """Train the simplified toxicity prediction model"""
    
    print("🚀 Training simplified toxicity prediction model...")
    print("=" * 60)
    
    # Create dataset
    df = create_synthetic_dataset(1000)
    
    # Separate features and target
    feature_columns = ['Size_nm', 'BandGap', 'ZetaPotential', 'Concentration_mM']
    X = df[feature_columns]
    y = df['Lifespan_Score']
    
    print(f"📊 Dataset created with {len(df)} samples")
    print(f"📈 Features: {feature_columns}")
    print(f"🎯 Target: Lifespan_Score (toxicity)")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"\n📋 Training set: {len(X_train)} samples")
    print(f"📋 Test set: {len(X_test)} samples")
    
    # Create and fit scaler
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    print("✅ Features standardized using StandardScaler")
    
    # Create and train model
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=12,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    
    print("🤖 Training RandomForest model...")
    model.fit(X_train_scaled, y_train)
    
    # Make predictions
    y_pred_train = model.predict(X_train_scaled)
    y_pred_test = model.predict(X_test_scaled)
    
    # Evaluate model
    train_mse = mean_squared_error(y_train, y_pred_train)
    test_mse = mean_squared_error(y_test, y_pred_test)
    train_r2 = r2_score(y_train, y_pred_train)
    test_r2 = r2_score(y_test, y_pred_test)
    train_mae = mean_absolute_error(y_train, y_pred_train)
    test_mae = mean_absolute_error(y_test, y_pred_test)
    
    print(f"\n📊 Model Performance:")
    print(f"   Training R² Score: {train_r2:.3f}")
    print(f"   Test R² Score: {test_r2:.3f}")
    print(f"   Training MSE: {train_mse:.3f}")
    print(f"   Test MSE: {test_mse:.3f}")
    print(f"   Training MAE: {train_mae:.3f}")
    print(f"   Test MAE: {test_mae:.3f}")
    
    # Feature importance
    feature_importance = model.feature_importances_
    print(f"\n📈 Feature Importance:")
    for feature, importance in zip(feature_columns, feature_importance):
        print(f"   {feature}: {importance:.3f}")
    
    # Save model and scaler
    model_data = {
        'model': model,
        'scaler': scaler,
        'feature_columns': feature_columns
    }
    
    joblib.dump(model_data, 'toxicity_model.pkl')
    print(f"\n💾 Model saved as: toxicity_model.pkl")
    
    # Test prediction
    test_sample = np.array([[
        20.0,   # Size_nm
        2.1,    # BandGap
        -25.0,  # ZetaPotential
        0.1     # Concentration_mM
    ]])
    
    test_sample_scaled = scaler.transform(test_sample)
    prediction = model.predict(test_sample_scaled)[0]
    
    print(f"\n🧪 Test Prediction:")
    print(f"   Input: Size_nm=20.0, BandGap=2.1, ZetaPotential=-25.0, Concentration_mM=0.1")
    print(f"   Predicted Toxicity Score: {prediction:.2f}")
    
    # Dataset statistics
    print(f"\n📋 Dataset Statistics:")
    print(df.describe())
    
    return model_data

if __name__ == "__main__":
    train_model() 
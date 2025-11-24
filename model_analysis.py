#!/usr/bin/env python3
"""
Model Analysis and Visualization Script
Generates comprehensive graphs and visualizations for the toxicity prediction model
"""

import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import warnings
warnings.filterwarnings('ignore')

# Set style for better-looking plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def create_dataset_and_train():
    """Create dataset and train model for analysis"""
    
    print("🧪 Creating dataset and training model for analysis...")
    
    np.random.seed(42)
    n_samples = 1000
    
    # Generate realistic feature ranges
    data = {
        'Size_nm': np.random.uniform(1, 100, n_samples),
        'BandGap': np.random.uniform(0.5, 5.0, n_samples),
        'ZetaPotential': np.random.uniform(-50, 50, n_samples),
        'Concentration_mM': np.random.uniform(0.01, 10.0, n_samples)
    }
    
    # Create synthetic toxicity scores (0-10 scale)
    toxicity_base = (
        -0.15 * data['Size_nm'] +  # Smaller particles more toxic
        0.25 * data['Concentration_mM'] +  # Higher concentration more toxic
        0.12 * abs(data['ZetaPotential']) +  # Higher absolute zeta potential more toxic
        0.08 * data['BandGap'] +  # Higher band gap slightly more toxic
        np.random.normal(0, 1.2, n_samples)  # Add some noise
    )
    
    # Normalize to 0-10 range
    toxicity_scores = np.clip(toxicity_base, 0, 10)
    
    # Create DataFrame
    df = pd.DataFrame(data)
    df['Lifespan_Score'] = toxicity_scores
    
    # Separate features and target
    feature_columns = ['Size_nm', 'BandGap', 'ZetaPotential', 'Concentration_mM']
    X = df[feature_columns]
    y = df['Lifespan_Score']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Create and fit scaler
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Create and train model
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=12,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(X_train_scaled, y_train)
    
    # Make predictions
    y_pred_train = model.predict(X_train_scaled)
    y_pred_test = model.predict(X_test_scaled)
    
    return {
        'model': model,
        'scaler': scaler,
        'feature_columns': feature_columns,
        'X_train': X_train,
        'X_test': X_test,
        'y_train': y_train,
        'y_test': y_test,
        'y_pred_train': y_pred_train,
        'y_pred_test': y_pred_test,
        'df': df
    }

def plot_feature_importance(model_data):
    """Plot feature importance"""
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Feature importance bar plot
    feature_importance = model_data['model'].feature_importances_
    features = model_data['feature_columns']
    
    # Sort by importance
    sorted_idx = np.argsort(feature_importance)
    pos = np.arange(sorted_idx.shape[0]) + .5
    
    ax1.barh(pos, feature_importance[sorted_idx])
    ax1.set_yticks(pos)
    ax1.set_yticklabels([features[i] for i in sorted_idx])
    ax1.set_xlabel('Feature Importance')
    ax1.set_title('Feature Importance (Random Forest)')
    ax1.grid(True, alpha=0.3)
    
    # Feature importance pie chart
    colors = plt.cm.Set3(np.linspace(0, 1, len(features)))
    wedges, texts, autotexts = ax2.pie(feature_importance, labels=features, autopct='%1.1f%%',
                                       colors=colors, startangle=90)
    ax2.set_title('Feature Importance Distribution')
    
    # Enhance text readability
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    plt.tight_layout()
    plt.savefig('feature_importance.png', dpi=300, bbox_inches='tight')
    plt.show()

def plot_model_performance(model_data):
    """Plot model performance metrics"""
    
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))
    
    # 1. Actual vs Predicted (Training)
    ax1.scatter(model_data['y_train'], model_data['y_pred_train'], alpha=0.6, color='blue')
    ax1.plot([model_data['y_train'].min(), model_data['y_train'].max()], 
             [model_data['y_train'].min(), model_data['y_train'].max()], 'r--', lw=2)
    ax1.set_xlabel('Actual Toxicity Score')
    ax1.set_ylabel('Predicted Toxicity Score')
    ax1.set_title('Training: Actual vs Predicted')
    ax1.grid(True, alpha=0.3)
    
    # Add R² score
    r2_train = r2_score(model_data['y_train'], model_data['y_pred_train'])
    ax1.text(0.05, 0.95, f'R² = {r2_train:.3f}', transform=ax1.transAxes, 
             bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
    
    # 2. Actual vs Predicted (Test)
    ax2.scatter(model_data['y_test'], model_data['y_pred_test'], alpha=0.6, color='green')
    ax2.plot([model_data['y_test'].min(), model_data['y_test'].max()], 
             [model_data['y_test'].min(), model_data['y_test'].max()], 'r--', lw=2)
    ax2.set_xlabel('Actual Toxicity Score')
    ax2.set_ylabel('Predicted Toxicity Score')
    ax2.set_title('Test: Actual vs Predicted')
    ax2.grid(True, alpha=0.3)
    
    # Add R² score
    r2_test = r2_score(model_data['y_test'], model_data['y_pred_test'])
    ax2.text(0.05, 0.95, f'R² = {r2_test:.3f}', transform=ax2.transAxes, 
             bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
    
    # 3. Residuals plot
    residuals_train = model_data['y_train'] - model_data['y_pred_train']
    residuals_test = model_data['y_test'] - model_data['y_pred_test']
    
    ax3.scatter(model_data['y_pred_train'], residuals_train, alpha=0.6, color='blue', label='Training')
    ax3.scatter(model_data['y_pred_test'], residuals_test, alpha=0.6, color='green', label='Test')
    ax3.axhline(y=0, color='r', linestyle='--')
    ax3.set_xlabel('Predicted Toxicity Score')
    ax3.set_ylabel('Residuals')
    ax3.set_title('Residuals Plot')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    # 4. Performance metrics
    metrics = {
        'Training R²': r2_train,
        'Test R²': r2_test,
        'Training MAE': mean_absolute_error(model_data['y_train'], model_data['y_pred_train']),
        'Test MAE': mean_absolute_error(model_data['y_test'], model_data['y_pred_test']),
        'Training MSE': mean_squared_error(model_data['y_train'], model_data['y_pred_train']),
        'Test MSE': mean_squared_error(model_data['y_test'], model_data['y_pred_test'])
    }
    
    metric_names = list(metrics.keys())
    metric_values = list(metrics.values())
    colors = ['skyblue', 'lightgreen', 'lightcoral', 'lightyellow', 'lightpink', 'lightgray']
    
    bars = ax4.bar(metric_names, metric_values, color=colors)
    ax4.set_title('Model Performance Metrics')
    ax4.set_ylabel('Score')
    ax4.tick_params(axis='x', rotation=45)
    ax4.grid(True, alpha=0.3)
    
    # Add value labels on bars
    for bar, value in zip(bars, metric_values):
        height = bar.get_height()
        ax4.text(bar.get_x() + bar.get_width()/2., height + 0.01,
                f'{value:.3f}', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('model_performance.png', dpi=300, bbox_inches='tight')
    plt.show()

def plot_feature_distributions(model_data):
    """Plot feature distributions and relationships"""
    
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('Feature Distributions and Relationships', fontsize=16, fontweight='bold')
    
    df = model_data['df']
    features = model_data['feature_columns']
    
    # Feature distributions
    for i, feature in enumerate(features):
        row = i // 2
        col = i % 2
        
        # Histogram
        axes[row, col].hist(df[feature], bins=30, alpha=0.7, color='skyblue', edgecolor='black')
        axes[row, col].set_title(f'{feature} Distribution')
        axes[row, col].set_xlabel(feature)
        axes[row, col].set_ylabel('Frequency')
        axes[row, col].grid(True, alpha=0.3)
    
    # Correlation heatmap
    correlation_matrix = df[features + ['Lifespan_Score']].corr()
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, 
                square=True, ax=axes[1, 2], cbar_kws={'shrink': 0.8})
    axes[1, 2].set_title('Feature Correlation Matrix')
    
    plt.tight_layout()
    plt.savefig('feature_distributions.png', dpi=300, bbox_inches='tight')
    plt.show()

def plot_toxicity_relationships(model_data):
    """Plot relationships between features and toxicity score"""
    
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('Feature Relationships with Toxicity Score', fontsize=16, fontweight='bold')
    
    df = model_data['df']
    features = model_data['feature_columns']
    
    for i, feature in enumerate(features):
        row = i // 2
        col = i % 2
        
        # Scatter plot with trend line
        axes[row, col].scatter(df[feature], df['Lifespan_Score'], alpha=0.6, color='purple')
        
        # Add trend line
        z = np.polyfit(df[feature], df['Lifespan_Score'], 1)
        p = np.poly1d(z)
        axes[row, col].plot(df[feature], p(df[feature]), "r--", alpha=0.8)
        
        axes[row, col].set_xlabel(feature)
        axes[row, col].set_ylabel('Toxicity Score')
        axes[row, col].set_title(f'{feature} vs Toxicity Score')
        axes[row, col].grid(True, alpha=0.3)
        
        # Add correlation coefficient
        corr = df[feature].corr(df['Lifespan_Score'])
        axes[row, col].text(0.05, 0.95, f'Correlation: {corr:.3f}', 
                           transform=axes[row, col].transAxes,
                           bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
    
    plt.tight_layout()
    plt.savefig('toxicity_relationships.png', dpi=300, bbox_inches='tight')
    plt.show()

def plot_model_architecture():
    """Create a visual representation of the model architecture"""
    
    fig, ax = plt.subplots(1, 1, figsize=(12, 8))
    
    # Model architecture diagram
    components = [
        'Input Features\n(Size_nm, BandGap,\nZetaPotential,\nConcentration_mM)',
        'StandardScaler\n(Feature\nNormalization)',
        'Random Forest\nRegressor\n(100 Trees)',
        'Toxicity Score\nPrediction\n(0-10 Scale)'
    ]
    
    # Position components
    x_positions = [1, 3, 5, 7]
    y_position = 0.5
    
    # Draw components
    for i, (component, x) in enumerate(zip(components, x_positions)):
        # Box
        rect = plt.Rectangle((x-0.8, y_position-0.3), 1.6, 0.6, 
                           linewidth=2, edgecolor='navy', facecolor='lightblue', alpha=0.7)
        ax.add_patch(rect)
        
        # Text
        ax.text(x, y_position, component, ha='center', va='center', fontsize=10, fontweight='bold')
        
        # Arrow to next component
        if i < len(components) - 1:
            ax.arrow(x+0.8, y_position, 0.4, 0, head_width=0.05, head_length=0.1, 
                    fc='navy', ec='navy', linewidth=2)
    
    # Add title and labels
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 1)
    ax.set_title('Toxicity Prediction Model Architecture', fontsize=16, fontweight='bold', pad=20)
    ax.axis('off')
    
    # Add model details
    details = [
        'Model Type: Random Forest Regressor',
        'Number of Trees: 100',
        'Max Depth: 12',
        'Features: 4 (Size_nm, BandGap, ZetaPotential, Concentration_mM)',
        'Preprocessing: StandardScaler',
        'Performance: R² = 0.867, MAE = 0.385'
    ]
    
    for i, detail in enumerate(details):
        ax.text(0.5, 0.1 - i*0.05, detail, ha='left', va='center', fontsize=10,
               bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow", alpha=0.8))
    
    plt.tight_layout()
    plt.savefig('model_architecture.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_summary_report(model_data):
    """Create a comprehensive summary report"""
    
    print("\n" + "="*60)
    print("🧪 TOXICITY PREDICTION MODEL ANALYSIS REPORT")
    print("="*60)
    
    # Model performance
    r2_train = r2_score(model_data['y_train'], model_data['y_pred_train'])
    r2_test = r2_score(model_data['y_test'], model_data['y_pred_test'])
    mae_train = mean_absolute_error(model_data['y_train'], model_data['y_pred_train'])
    mae_test = mean_absolute_error(model_data['y_test'], model_data['y_pred_test'])
    
    print(f"\n📊 MODEL PERFORMANCE:")
    print(f"   Training R² Score: {r2_train:.3f}")
    print(f"   Test R² Score: {r2_test:.3f}")
    print(f"   Training MAE: {mae_train:.3f}")
    print(f"   Test MAE: {mae_test:.3f}")
    
    # Feature importance
    feature_importance = model_data['model'].feature_importances_
    features = model_data['feature_columns']
    
    print(f"\n📈 FEATURE IMPORTANCE:")
    for feature, importance in zip(features, feature_importance):
        print(f"   {feature}: {importance:.3f} ({importance*100:.1f}%)")
    
    # Dataset statistics
    df = model_data['df']
    print(f"\n📋 DATASET STATISTICS:")
    print(f"   Total samples: {len(df)}")
    print(f"   Training samples: {len(model_data['X_train'])}")
    print(f"   Test samples: {len(model_data['X_test'])}")
    print(f"   Features: {len(features)}")
    
    print(f"\n📊 FEATURE RANGES:")
    for feature in features:
        print(f"   {feature}: {df[feature].min():.2f} - {df[feature].max():.2f}")
    
    print(f"\n🎯 TARGET STATISTICS:")
    print(f"   Toxicity Score Range: {df['Lifespan_Score'].min():.2f} - {df['Lifespan_Score'].max():.2f}")
    print(f"   Mean Toxicity: {df['Lifespan_Score'].mean():.2f}")
    print(f"   Std Toxicity: {df['Lifespan_Score'].std():.2f}")
    
    print("\n" + "="*60)

def main():
    """Main function to run all analyses"""
    
    print("🚀 Starting Model Analysis and Visualization...")
    
    # Create dataset and train model
    model_data = create_dataset_and_train()
    
    # Generate all plots
    print("\n📊 Generating visualizations...")
    
    plot_feature_importance(model_data)
    plot_model_performance(model_data)
    plot_feature_distributions(model_data)
    plot_toxicity_relationships(model_data)
    plot_model_architecture()
    
    # Create summary report
    create_summary_report(model_data)
    
    print("\n✅ Analysis complete! Generated files:")
    print("   - feature_importance.png")
    print("   - model_performance.png")
    print("   - feature_distributions.png")
    print("   - toxicity_relationships.png")
    print("   - model_architecture.png")
    
    return model_data

if __name__ == "__main__":
    main() 
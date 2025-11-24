from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os
import numpy as np

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Load the pre-trained model
try:
    model_data = joblib.load('toxicity_model.pkl')
    model = model_data['model']
    scaler = model_data['scaler']
    feature_columns = model_data['feature_columns']
    print("Model loaded successfully!")
    print(f"Features: {feature_columns}")
except FileNotFoundError:
    print("Warning: toxicity_model.pkl not found. Creating a dummy model for demonstration.")
    # Create a dummy model for demonstration purposes
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.preprocessing import StandardScaler
    model = RandomForestRegressor(n_estimators=10, random_state=42)
    scaler = StandardScaler()
    feature_columns = ['Size_nm', 'BandGap', 'ZetaPotential', 'Concentration_mM']
    # Train on dummy data
    X_dummy = np.random.rand(100, 4)  # 4 features
    y_dummy = np.random.rand(100) * 10  # Random toxicity scores
    scaler.fit(X_dummy)
    X_dummy_scaled = scaler.transform(X_dummy)
    model.fit(X_dummy_scaled, y_dummy)

@app.route('/')
def home():
    return jsonify({
        "message": "Simplified Toxicity Prediction API",
        "endpoints": {
            "predict": "/predict (POST)"
        },
        "required_features": feature_columns,
        "model_info": {
            "type": "RandomForest with StandardScaler",
            "features": len(feature_columns),
            "scaler": "StandardScaler"
        }
    })

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get JSON data from request
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        # Check if all required features are present
        missing_features = [feature for feature in feature_columns if feature not in data]
        if missing_features:
            return jsonify({
                "error": f"Missing required features: {missing_features}"
            }), 400
        
        # Extract features in the correct order
        features = [float(data[feature]) for feature in feature_columns]
        
        # Reshape for single prediction
        features_array = np.array(features).reshape(1, -1)
        
        # Scale the features
        features_scaled = scaler.transform(features_array)
        
        # Make prediction
        prediction = model.predict(features_scaled)[0]
        
        # Round to 2 decimal places
        toxicity_score = round(float(prediction), 2)
        
        return jsonify({
            "toxicity_score": toxicity_score,
            "features_used": dict(zip(feature_columns, features)),
            "model_info": {
                "features_scaled": features_scaled.tolist(),
                "prediction_raw": float(prediction)
            }
        })
        
    except ValueError as e:
        return jsonify({"error": f"Invalid input data: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"error": f"Prediction error: {str(e)}"}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "healthy", 
        "model_loaded": model is not None,
        "scaler_loaded": scaler is not None,
        "features": feature_columns
    })

if __name__ == '__main__':
    print("Starting Simplified Toxicity Prediction API...")
    print(f"Features: {feature_columns}")
    
    # Get port from environment variable (for deployment) or use default
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    print(f"API will be available at: http://localhost:{port}")
    print("Frontend should be running at: http://localhost:3000")
    
    app.run(debug=debug, host='0.0.0.0', port=port) 
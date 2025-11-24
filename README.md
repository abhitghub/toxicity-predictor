# 🧪 Simplified Nanoparticle Toxicity Prediction App

A fullstack web application for predicting nanoparticle toxicity using machine learning. Built with React frontend and Flask backend, featuring a simplified 4-feature model.

## 🚀 Features

- **Simplified Model**: Uses only 4 key nanoparticle properties
- **Interactive Form**: User-friendly interface for inputting nanoparticle properties
- **Real-time Prediction**: Instant toxicity score calculation
- **Modern UI**: Beautiful, responsive design with scientific theme
- **Web Deployment Ready**: Configured for multiple deployment platforms
- **CORS Enabled**: Seamless communication between frontend and backend

## 📋 Required Features (Simplified)

The application uses only 4 nanoparticle properties:

1. **Size_nm** - Size in nanometers (1-100 nm)
2. **BandGap** - Band gap energy in eV (0.5-5.0 eV)
3. **ZetaPotential** - Zeta potential in mV (-50 to +50 mV)
4. **Concentration_mM** - Concentration in millimolar (0.01-10.0 mM)

## 🛠️ Technology Stack

### Backend
- **Flask** - Python web framework
- **Flask-CORS** - Cross-origin resource sharing
- **joblib** - Model serialization
- **scikit-learn** - Machine learning library with StandardScaler
- **numpy** - Numerical computing
- **pandas** - Data manipulation
- **gunicorn** - Production WSGI server

### Frontend
- **React** - JavaScript library for building user interfaces
- **Create React App** - React development environment
- **Modern CSS** - Responsive design with gradients and animations

### Model
- **RandomForest Regressor** - Machine learning algorithm
- **StandardScaler** - Feature preprocessing
- **R² Score**: 0.867 (Excellent performance)
- **MAE**: 0.385

## 📦 Installation & Setup

### Prerequisites
- Python 3.7+
- Node.js 14+
- npm or yarn

### Backend Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Train the model (optional - pre-trained model included):**
   ```bash
   python train_model.py
   ```

3. **Run the Flask backend:**
   ```bash
   python app.py
   ```
   The backend will be available at: `http://localhost:5000`

### Frontend Setup

1. **Navigate to the client directory:**
   ```bash
   cd client
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the React development server:**
   ```bash
   npm start
   ```
   The frontend will be available at: `http://localhost:3000`

## 🎯 Usage

1. **Open your browser** and navigate to `http://localhost:3000`

2. **Fill in the form** with nanoparticle properties:
   - All fields are required
   - Enter numeric values within the specified ranges
   - Use decimal points for fractional values

3. **Click "Predict Toxicity"** to get the toxicity score

4. **View the results**:
   - Toxicity score (rounded to 2 decimal places)
   - All input features used for prediction
   - Model performance metrics

5. **Reset the form** using the "Reset Form" button for new predictions

## 🌐 Web Deployment

### Quick Deployment Options

**Option 1: Railway (Recommended)**
- Sign up at [railway.app](https://railway.app)
- Connect your GitHub repository
- Automatic deployment with environment detection

**Option 2: Render**
- Sign up at [render.com](https://render.com)
- Create new Web Service
- Connect GitHub repository

**Option 3: Heroku**
- Follow detailed guide in `deploy_heroku.md`

### Environment Variables

**Backend:**
```bash
FLASK_ENV=production
PORT=5000  # Set by platform
```

**Frontend:**
```bash
REACT_APP_API_URL=https://your-backend-url.com
```

For detailed deployment instructions, see `DEPLOYMENT_GUIDE.md`

## 🔧 API Endpoints

### Backend API (`http://localhost:5000`)

- **GET /** - API information and available endpoints
- **POST /predict** - Predict toxicity score
- **GET /health** - Health check endpoint

### Example API Request

```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Size_nm": 20.0,
    "BandGap": 2.1,
    "ZetaPotential": -25.0,
    "Concentration_mM": 0.1
  }'
```

### Example API Response

```json
{
  "toxicity_score": 0.62,
  "features_used": {
    "Size_nm": 20.0,
    "BandGap": 2.1,
    "ZetaPotential": -25.0,
    "Concentration_mM": 0.1
  },
  "model_info": {
    "features_scaled": [[-1.02, -0.52, -0.86, -1.68]],
    "prediction_raw": 0.62
  }
}
```

## 📁 Project Structure

```
toxicity-prediction-app/
├── app.py                 # Flask backend application
├── train_model.py         # Model training script
├── toxicity_model.pkl     # Pre-trained model
├── requirements.txt       # Python dependencies
├── Procfile              # Heroku deployment config
├── railway.json          # Railway deployment config
├── runtime.txt           # Python version specification
├── deploy.sh             # Automated deployment script
├── DEPLOYMENT_GUIDE.md   # Comprehensive deployment guide
├── deploy_heroku.md      # Heroku-specific deployment guide
├── README.md             # This file
└── client/               # React frontend
    ├── public/
    ├── src/
    │   ├── App.js        # Main React component
    │   ├── App.css       # Styling
    │   ├── config.js     # API configuration
    │   └── index.js      # React entry point
    ├── package.json      # Node.js dependencies
    └── README.md         # React app documentation
```

## 🔍 Troubleshooting

### Common Issues

1. **Port already in use:**
   - Backend: Change port in `app.py` or use environment variable
   - Frontend: React will automatically suggest an alternative port

2. **CORS errors:**
   - Ensure Flask-CORS is properly installed
   - Check that the backend is running on the correct port

3. **Model not found:**
   - The app will create a dummy model if `toxicity_model.pkl` is missing
   - Run `python train_model.py` to create a new model

4. **Dependencies issues:**
   - Backend: `pip install -r requirements.txt`
   - Frontend: `cd client && npm install`

### Development Tips

- **Backend debugging:** Flask runs in debug mode by default
- **Frontend hot reload:** React automatically reloads on file changes
- **API testing:** Use the `/health` endpoint to verify backend status
- **Model training:** Use `train_model.py` to retrain with new data

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the API documentation
3. Test with the provided example data
4. Ensure all dependencies are properly installed
5. Check deployment guides for web hosting issues

---

**Happy Predicting! 🧪✨** 
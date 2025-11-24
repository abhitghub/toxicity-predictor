# 🚀 Quick Start Guide

## ⚡ Get Started in 3 Steps

### 1. Install Dependencies

**Backend (Python):**
```bash
pip install -r requirements.txt
```

**Frontend (Node.js):**
```bash
cd client
npm install
cd ..
```

### 2. Start the Application

**Option A: Use the launcher scripts (Recommended)**

**Windows:**
```bash
start_app.bat
```

**Unix/Linux/Mac:**
```bash
./start_app.sh
```

**Option B: Manual start**

**Terminal 1 - Backend:**
```bash
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd client
npm start
```

### 3. Access the Application

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:5000

## 🧪 Test the Application

1. Open http://localhost:3000 in your browser
2. Fill in the form with sample data:
   - Nanoparticle: `1`
   - AtomicWeight: `55.85`
   - Size_nm: `20`
   - BandGap: `2.1`
   - Electronegativity: `1.83`
   - ZetaPotential: `-25`
   - Shape_Factor: `1.2`
   - Concentration_mM: `0.1`
   - Climbing_Ability: `0.8`
3. Click "Predict Toxicity"
4. View the predicted toxicity score!

## 📁 Project Files

- `app.py` - Flask backend with toxicity prediction API
- `toxicity_model.pkl` - Pre-trained machine learning model
- `client/` - React frontend application
- `requirements.txt` - Python dependencies
- `README.md` - Complete documentation

## 🔧 API Testing

Test the backend directly:
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Nanoparticle": 1.0,
    "AtomicWeight": 55.85,
    "Size_nm": 20.0,
    "BandGap": 2.1,
    "Electronegativity": 1.83,
    "ZetaPotential": -25.0,
    "Shape_Factor": 1.2,
    "Concentration_mM": 0.1,
    "Climbing_Ability": 0.8
  }'
```

## 🆘 Troubleshooting

- **Port conflicts:** React will suggest alternative ports automatically
- **Model not found:** The app creates a dummy model if `toxicity_model.pkl` is missing
- **CORS errors:** Ensure both backend and frontend are running
- **Dependencies:** Run the launcher scripts to auto-install missing packages

---

**🎉 You're all set! The toxicity prediction app is ready to use.** 
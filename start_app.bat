@echo off
echo 🧪 Toxicity Prediction App - Windows Launcher
echo ================================================

echo.
echo 🔍 Checking Python dependencies...
python -c "import flask, flask_cors, joblib, numpy, sklearn" 2>nul
if errorlevel 1 (
    echo ❌ Missing Python packages. Installing...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install Python dependencies
        pause
        exit /b 1
    )
) else (
    echo ✅ Python dependencies are ready
)

echo.
echo 🔍 Checking Node.js dependencies...
if not exist "client\node_modules" (
    echo ❌ Missing Node.js packages. Installing...
    cd client
    npm install
    if errorlevel 1 (
        echo ❌ Failed to install Node.js dependencies
        pause
        exit /b 1
    )
    cd ..
) else (
    echo ✅ Node.js dependencies are ready
)

echo.
echo 🎯 Choose what to start:
echo 1. Backend only (Flask API)
echo 2. Frontend only (React app)
echo 3. Both (requires two command windows)
echo 4. Exit

set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" (
    echo.
    echo 🚀 Starting Flask backend...
    echo Backend will be available at: http://localhost:5000
    python app.py
) else if "%choice%"=="2" (
    echo.
    echo 🚀 Starting React frontend...
    echo Frontend will be available at: http://localhost:3000
    cd client
    npm start
) else if "%choice%"=="3" (
    echo.
    echo 📋 To run both components:
    echo 1. This window will start the backend
    echo 2. Open a new command window
    echo 3. Navigate to this directory
    echo 4. Run: start_app.bat
    echo 5. Choose option 2 (Frontend only)
    echo.
    echo 🚀 Starting Flask backend...
    echo Backend will be available at: http://localhost:5000
    python app.py
) else if "%choice%"=="4" (
    echo 👋 Goodbye!
) else (
    echo ❌ Invalid choice. Please run the script again.
)

pause 
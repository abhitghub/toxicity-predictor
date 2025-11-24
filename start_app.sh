#!/bin/bash

echo "🧪 Toxicity Prediction App - Unix Launcher"
echo "================================================"

echo ""
echo "🔍 Checking Python dependencies..."
python3 -c "import flask, flask_cors, joblib, numpy, sklearn" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ Missing Python packages. Installing..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install Python dependencies"
        exit 1
    fi
else
    echo "✅ Python dependencies are ready"
fi

echo ""
echo "🔍 Checking Node.js dependencies..."
if [ ! -d "client/node_modules" ]; then
    echo "❌ Missing Node.js packages. Installing..."
    cd client
    npm install
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install Node.js dependencies"
        exit 1
    fi
    cd ..
else
    echo "✅ Node.js dependencies are ready"
fi

echo ""
echo "🎯 Choose what to start:"
echo "1. Backend only (Flask API)"
echo "2. Frontend only (React app)"
echo "3. Both (requires two terminal windows)"
echo "4. Exit"

read -p "Enter your choice (1-4): " choice

case $choice in
    1)
        echo ""
        echo "🚀 Starting Flask backend..."
        echo "Backend will be available at: http://localhost:5000"
        python3 app.py
        ;;
    2)
        echo ""
        echo "🚀 Starting React frontend..."
        echo "Frontend will be available at: http://localhost:3000"
        cd client
        npm start
        ;;
    3)
        echo ""
        echo "📋 To run both components:"
        echo "1. This terminal will start the backend"
        echo "2. Open a new terminal window"
        echo "3. Navigate to this directory"
        echo "4. Run: ./start_app.sh"
        echo "5. Choose option 2 (Frontend only)"
        echo ""
        echo "🚀 Starting Flask backend..."
        echo "Backend will be available at: http://localhost:5000"
        python3 app.py
        ;;
    4)
        echo "👋 Goodbye!"
        ;;
    *)
        echo "❌ Invalid choice. Please run the script again."
        ;;
esac 
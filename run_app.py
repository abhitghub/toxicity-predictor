#!/usr/bin/env python3
"""
Helper script to run the Toxicity Prediction App
This script provides an easy way to start both backend and frontend
"""

import os
import sys
import subprocess
import time
import webbrowser
from pathlib import Path

def check_python_dependencies():
    """Check if required Python packages are installed"""
    required_packages = ['flask', 'flask_cors', 'joblib', 'numpy', 'sklearn']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing Python packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Install missing packages with:")
        print("   pip install -r requirements.txt")
        return False
    
    print("✅ All Python dependencies are installed")
    return True

def check_node_dependencies():
    """Check if Node.js dependencies are installed"""
    client_dir = Path("client")
    node_modules = client_dir / "node_modules"
    
    if not client_dir.exists():
        print("❌ Client directory not found")
        return False
    
    if not node_modules.exists():
        print("❌ Node.js dependencies not installed")
        print("📦 Install with: cd client && npm install")
        return False
    
    print("✅ Node.js dependencies are installed")
    return True

def start_backend():
    """Start the Flask backend"""
    print("\n🚀 Starting Flask backend...")
    print("   Backend will be available at: http://localhost:5000")
    
    try:
        # Start the Flask app
        subprocess.run([sys.executable, "app.py"], check=True)
    except KeyboardInterrupt:
        print("\n⏹️  Backend stopped by user")
    except Exception as e:
        print(f"❌ Error starting backend: {e}")

def start_frontend():
    """Start the React frontend"""
    print("\n🚀 Starting React frontend...")
    print("   Frontend will be available at: http://localhost:3000")
    
    try:
        # Change to client directory and start React
        os.chdir("client")
        subprocess.run(["npm", "start"], check=True)
    except KeyboardInterrupt:
        print("\n⏹️  Frontend stopped by user")
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")

def main():
    """Main function to run the application"""
    print("🧪 Toxicity Prediction App - Launcher")
    print("=" * 50)
    
    # Check dependencies
    print("\n🔍 Checking dependencies...")
    python_ok = check_python_dependencies()
    node_ok = check_node_dependencies()
    
    if not python_ok or not node_ok:
        print("\n❌ Please install missing dependencies before running the app")
        return
    
    print("\n✅ All dependencies are ready!")
    
    # Ask user which component to start
    print("\n🎯 Choose what to start:")
    print("1. Backend only (Flask API)")
    print("2. Frontend only (React app)")
    print("3. Both (requires two terminal windows)")
    print("4. Exit")
    
    while True:
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            start_backend()
            break
        elif choice == "2":
            start_frontend()
            break
        elif choice == "3":
            print("\n📋 To run both components:")
            print("1. Open a new terminal window")
            print("2. In the first terminal, run: python run_app.py")
            print("3. Choose option 1 (Backend only)")
            print("4. In the second terminal, run: python run_app.py")
            print("5. Choose option 2 (Frontend only)")
            print("\n🌐 Once both are running, open: http://localhost:3000")
            break
        elif choice == "4":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main() 
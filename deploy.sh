#!/bin/bash

echo "🚀 Toxicity Predictor Deployment Script"
echo "========================================"

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "📁 Initializing git repository..."
    git init
    git add .
    git commit -m "Initial commit for deployment"
fi

# Check if Heroku CLI is installed
if ! command -v heroku &> /dev/null; then
    echo "❌ Heroku CLI not found. Please install it first:"
    echo "   https://devcenter.heroku.com/articles/heroku-cli"
    exit 1
fi

# Check if user is logged into Heroku
if ! heroku auth:whoami &> /dev/null; then
    echo "🔐 Please login to Heroku first:"
    heroku login
fi

# Create Heroku app if it doesn't exist
APP_NAME="toxicity-predictor-$(date +%s)"
echo "🏗️  Creating Heroku app: $APP_NAME"
heroku create $APP_NAME

# Set environment variables
echo "⚙️  Setting environment variables..."
heroku config:set FLASK_ENV=production

# Add buildpacks
echo "📦 Adding buildpacks..."
heroku buildpacks:add --index 1 heroku/nodejs
heroku buildpacks:add --index 2 heroku/python

# Deploy
echo "🚀 Deploying to Heroku..."
git add .
git commit -m "Deploy to Heroku"
git push heroku main

# Open the app
echo "🌐 Opening deployed app..."
heroku open

echo "✅ Deployment complete!"
echo "📋 Your app is available at: https://$APP_NAME.herokuapp.com"
echo ""
echo "🔧 Next steps:"
echo "   1. Deploy frontend to Netlify/Vercel"
echo "   2. Update API URL in frontend"
echo "   3. Test the application" 
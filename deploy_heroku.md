# 🚀 Deploy to Heroku

## Prerequisites
- Heroku CLI installed
- Git repository initialized
- Heroku account

## Backend Deployment (Flask API)

### 1. Initialize Git (if not already done)
```bash
git init
git add .
git commit -m "Initial commit for Heroku deployment"
```

### 2. Create Heroku App
```bash
heroku create your-toxicity-predictor-api
```

### 3. Set Environment Variables
```bash
heroku config:set FLASK_ENV=production
```

### 4. Deploy Backend
```bash
git push heroku main
```

### 5. Verify Deployment
```bash
heroku open
```

## Frontend Deployment (React App)

### Option 1: Deploy to Heroku (Static Build)

1. **Add buildpack for Node.js:**
```bash
heroku buildpacks:add --index 1 heroku/nodejs
```

2. **Add buildpack for Python:**
```bash
heroku buildpacks:add --index 2 heroku/python
```

3. **Create package.json in root directory:**
```json
{
  "name": "toxicity-predictor",
  "version": "1.0.0",
  "engines": {
    "node": "18.x"
  },
  "scripts": {
    "build": "cd client && npm install && npm run build",
    "start": "cd client && npm start"
  }
}
```

4. **Deploy:**
```bash
git add .
git commit -m "Add frontend deployment config"
git push heroku main
```

### Option 2: Deploy to Netlify (Recommended for Frontend)

1. **Build the React app:**
```bash
cd client
npm run build
```

2. **Deploy to Netlify:**
   - Go to [netlify.com](https://netlify.com)
   - Drag and drop the `client/build` folder
   - Or connect your GitHub repository

3. **Update API URL in frontend:**
   - Replace `http://localhost:5000` with your Heroku API URL
   - Example: `https://your-toxicity-predictor-api.herokuapp.com`

## Environment Variables

### Backend (.env file for local development)
```
FLASK_ENV=development
PORT=5000
```

### Frontend (update API URL)
In `client/src/App.js`, update the fetch URL:
```javascript
const response = await fetch('https://your-heroku-app.herokuapp.com/predict', {
  // ... rest of the code
});
```

## Alternative Deployment Options

### 1. Railway
- Similar to Heroku
- Free tier available
- Easy deployment

### 2. Render
- Free tier available
- Automatic deployments
- Good for both frontend and backend

### 3. Vercel
- Great for frontend deployment
- Automatic deployments
- Free tier available

## Troubleshooting

### Common Issues:
1. **Build fails:** Check if all dependencies are in requirements.txt
2. **Model not found:** Ensure toxicity_model.pkl is committed to git
3. **CORS errors:** Verify CORS is properly configured
4. **Port issues:** Use environment variables for port configuration

### Commands to check deployment:
```bash
# Check logs
heroku logs --tail

# Check app status
heroku ps

# Open app
heroku open

# Check config vars
heroku config
```

## Production Considerations

1. **Security:**
   - Use HTTPS
   - Add rate limiting
   - Validate inputs

2. **Performance:**
   - Enable caching
   - Optimize model loading
   - Use CDN for static files

3. **Monitoring:**
   - Add logging
   - Monitor API usage
   - Set up alerts

## Cost Estimation

- **Heroku:** Free tier available, paid plans start at $7/month
- **Netlify:** Free tier available, paid plans start at $19/month
- **Railway:** Free tier available, paid plans start at $5/month 
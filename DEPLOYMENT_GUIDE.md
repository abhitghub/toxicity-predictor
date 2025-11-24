
# 🌐 Web Deployment Guide

## 🚀 Quick Deployment Options

### Option 1: Railway (Recommended - Easiest)
**Best for:** Fullstack deployment, free tier, easy setup

1. **Sign up at [railway.app](https://railway.app)**
2. **Connect your GitHub repository**
3. **Railway will automatically detect and deploy both frontend and backend**
4. **Set environment variables:**
   - `FLASK_ENV=production`
   - `REACT_APP_API_URL=https://your-railway-app.railway.app`

### Option 2: Render (Great Alternative)
**Best for:** Free tier, automatic deployments

1. **Sign up at [render.com](https://render.com)**
2. **Create a new Web Service**
3. **Connect your GitHub repository**
4. **Set build command:** `pip install -r requirements.txt && cd client && npm install && npm run build`
5. **Set start command:** `gunicorn app:app`

### Option 3: Heroku (Traditional)
**Best for:** Established platform, good documentation

Follow the detailed guide in `deploy_heroku.md`

## 📋 Pre-Deployment Checklist

### ✅ Backend (Flask)
- [ ] `toxicity_model.pkl` is in the root directory
- [ ] `requirements.txt` includes all dependencies
- [ ] `Procfile` is created
- [ ] Environment variables are configured
- [ ] CORS is enabled
- [ ] Health check endpoint exists (`/health`)

### ✅ Frontend (React)
- [ ] `config.js` is set up for environment switching
- [ ] API URL is configurable via environment variables
- [ ] Build script works (`npm run build`)
- [ ] All dependencies are in `package.json`

## 🔧 Environment Variables

### Backend Variables
```bash
FLASK_ENV=production
PORT=5000  # Usually set by platform
```

### Frontend Variables
```bash
REACT_APP_API_URL=https://your-backend-url.com
```

## 🌍 Platform-Specific Instructions

### Railway Deployment

1. **Create account and connect GitHub**
2. **Create new project from GitHub repo**
3. **Railway will auto-detect the stack**
4. **Set environment variables in Railway dashboard**
5. **Deploy automatically on git push**

### Render Deployment

1. **Create account at render.com**
2. **New Web Service → Connect GitHub**
3. **Configure:**
   - **Name:** toxicity-predictor
   - **Environment:** Python
   - **Build Command:** `pip install -r requirements.txt && cd client && npm install && npm run build`
   - **Start Command:** `gunicorn app:app`
4. **Set environment variables**
5. **Deploy**

### Netlify (Frontend Only)

1. **Build locally:**
   ```bash
   cd client
   npm run build
   ```
2. **Deploy build folder to Netlify**
3. **Set environment variable:** `REACT_APP_API_URL`

### Vercel (Frontend Only)

1. **Connect GitHub repository**
2. **Vercel will auto-detect React app**
3. **Set environment variable:** `REACT_APP_API_URL`
4. **Deploy automatically**

## 🔍 Testing Your Deployment

### Backend Testing
```bash
# Test health endpoint
curl https://your-app.railway.app/health

# Test prediction endpoint
curl -X POST https://your-app.railway.app/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Size_nm": 20.0,
    "BandGap": 2.1,
    "ZetaPotential": -25.0,
    "Concentration_mM": 0.1
  }'
```

### Frontend Testing
1. **Open your deployed frontend URL**
2. **Fill in test data:**
   - Size_nm: `20`
   - BandGap: `2.1`
   - ZetaPotential: `-25`
   - Concentration_mM: `0.1`
3. **Click "Predict Toxicity"**
4. **Verify prediction works**

## 🛠️ Troubleshooting

### Common Issues

1. **Build Fails**
   - Check all dependencies in `requirements.txt`
   - Ensure `toxicity_model.pkl` is committed
   - Verify Python version compatibility

2. **CORS Errors**
   - Ensure CORS is properly configured in Flask
   - Check if frontend and backend URLs match

3. **Model Not Found**
   - Verify `toxicity_model.pkl` is in the repository
   - Check file path in `app.py`

4. **API Connection Issues**
   - Verify environment variables are set correctly
   - Check if backend is running and accessible

### Debug Commands

```bash
# Check logs (Railway)
railway logs

# Check logs (Render)
render logs

# Check logs (Heroku)
heroku logs --tail

# Test API locally
curl http://localhost:5000/health
```

## 💰 Cost Comparison

| Platform | Free Tier | Paid Plans | Best For |
|----------|-----------|------------|----------|
| Railway | ✅ $5 credit/month | $5+/month | Fullstack, easy |
| Render | ✅ Free | $7+/month | Reliable, simple |
| Heroku | ❌ Discontinued | $7+/month | Traditional, established |
| Netlify | ✅ Free | $19+/month | Frontend only |
| Vercel | ✅ Free | $20+/month | Frontend only |

## 🚀 Recommended Deployment Strategy

### For Beginners (Easiest)
1. **Deploy backend to Railway**
2. **Deploy frontend to Netlify**
3. **Connect them via environment variables**

### For Production
1. **Deploy fullstack to Railway or Render**
2. **Set up custom domain**
3. **Add monitoring and logging**
4. **Implement rate limiting**

## 📞 Support

If you encounter issues:
1. **Check platform documentation**
2. **Review logs for error messages**
3. **Test locally first**
4. **Verify all files are committed**

---

**🎉 Your toxicity prediction app will be live on the web!** 
# 🚨 LifeLine Agent - Simple API Setup

## ✅ Current Status
- **Backend**: Running perfectly on http://localhost:8000
- **Frontend**: Ready to run (needs streamlit in venv)
- **All Features**: Working with mock data

## 🔑 APIs TO CONNECT (Simple List)

### 1. Google Maps API (MOST IMPORTANT)
- **What it does**: Finds nearby hospitals, police, fire stations
- **Get it here**: https://console.cloud.google.com/
- **Cost**: $200 free credit monthly
- **Add to .env**: `GOOGLE_MAPS_API_KEY=your_key_here`

### 2. OpenWeather API (IMPORTANT)
- **What it does**: Weather alerts, disaster warnings
- **Get it here**: https://openweathermap.org/api
- **Cost**: FREE (1,000 calls/day)
- **Add to .env**: `OPENWEATHER_API_KEY=your_key_here`

### 3. News API (NICE TO HAVE)
- **What it does**: Emergency news, local alerts
- **Get it here**: https://newsapi.org/
- **Cost**: FREE (1,000 requests/day)
- **Add to .env**: `NEWS_API_KEY=your_key_here`

### 4. Twilio API (FOR SMS ALERTS)
- **What it does**: Send emergency SMS to family
- **Get it here**: https://console.twilio.com/
- **Cost**: $15 free trial
- **Add to .env**: 
  ```
  TWILIO_ACCOUNT_SID=your_sid_here
  TWILIO_AUTH_TOKEN=your_token_here
  TWILIO_PHONE_NUMBER=your_phone_here
  ```

## 🚀 How to Run Right Now

```bash
# 1. Start Backend (already running)
source venv/bin/activate
cd backend
python main.py

# 2. Start Frontend (in new terminal)
source venv/bin/activate
cd frontend
streamlit run app.py
```

## 📱 Access Points
- **Frontend**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## ✅ What Works Without APIs
- Emergency classification
- First aid guidance
- Mock location services
- Mock weather alerts
- Mock news alerts
- Mock SMS alerts
- Complete dashboard

## 🔧 What Needs APIs
- Real nearby services
- Real weather data
- Real emergency news
- Real SMS sending

**The app works perfectly right now with mock data!**

# LifeLine Agent - MultiToolsApi Assistant

A comprehensive emergency and safety assistance application that integrates multiple real-world APIs to help humans in emergency situations and everyday safety tasks.

## 🚨 Features

### Emergency Assistance
- **One-click Emergency Help**: Immediate emergency response with automatic service detection
- **Smart Emergency Classification**: Automatically detects medical, fire, police, weather, or general emergencies
- **Real-time Service Location**: Finds nearby hospitals, police stations, fire departments, and pharmacies
- **Emergency Communication**: Send SOS alerts to family and emergency contacts

### Safety Dashboard
- **Live Alerts Panel**: Weather alerts, disaster warnings, and local emergency news
- **Health & First Aid**: Comprehensive first aid guidance and health information
- **Family Connect**: Send "I'm safe" updates or emergency alerts via SMS/WhatsApp
- **Location Services**: GPS-based emergency service location

### API Integrations
- **Google Maps API**: Location services and nearby emergency facilities
- **OpenWeather API**: Weather alerts and disaster warnings
- **News API**: Local emergency news and safety updates
- **Health APIs**: First aid information and medical guidance
- **Twilio**: SMS and WhatsApp emergency communications

## 🏗️ Architecture

```
Lifeline/
├── backend/                 # FastAPI Backend
│   ├── main.py             # API entrypoint
│   ├── agents/             # Emergency agent logic
│   │   ├── emergency_agent.py
│   │   └── utils.py
│   ├── services/           # API service modules
│   │   ├── maps_api.py
│   │   ├── weather_api.py
│   │   ├── news_api.py
│   │   ├── health_api.py
│   │   └── comms_api.py
│   └── requirements.txt
├── frontend/               # Streamlit Frontend
│   ├── app.py             # Main dashboard
│   └── requirements.txt
├── config/                 # Configuration
│   ├── settings.py
│   └── .env.example
├── tests/                  # Test suite
│   ├── test_agents.py
│   ├── test_services.py
│   └── test_endpoints.py
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- API keys for integrated services (optional for demo mode)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Lifeline
   ```

2. **Set up the backend**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Set up the frontend**
   ```bash
   cd ../frontend
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp config/.env.example .env
   # Edit .env with your API keys
   ```

### Running the Application

1. **Start the backend server**
   ```bash
   cd backend
   python main.py
   ```
   The API will be available at `http://localhost:8000`

2. **Start the frontend dashboard**
   ```bash
   cd frontend
   streamlit run app.py
   ```
   The dashboard will be available at `http://localhost:8501`

## 🔧 Configuration

### API Keys Setup

Create a `.env` file in the project root with your API keys:

```env
# Google Maps API
GOOGLE_MAPS_API_KEY=your_google_maps_api_key_here

# OpenWeather API
OPENWEATHER_API_KEY=your_openweather_api_key_here

# News API
NEWS_API_KEY=your_news_api_key_here

# Twilio Configuration
TWILIO_ACCOUNT_SID=your_twilio_account_sid_here
TWILIO_AUTH_TOKEN=your_twilio_auth_token_here
TWILIO_PHONE_NUMBER=your_twilio_phone_number_here
```

### Demo Mode
The application works in demo mode without API keys, using mock data for testing and demonstration purposes.

## 📱 Usage

### Emergency Response
1. Click the **🚨 EMERGENCY HELP** button for immediate assistance
2. Describe your emergency situation
3. The system will automatically:
   - Classify the emergency type
   - Locate nearby emergency services
   - Provide first aid guidance
   - Send alerts to emergency contacts

### Safety Dashboard
- **Alerts Tab**: View weather warnings and emergency news
- **Services Tab**: Find nearby hospitals, police, fire stations
- **Health Tab**: Get first aid information and health guidance
- **Family Connect Tab**: Send safety updates to family and friends

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
pytest tests/

# Run specific test files
pytest tests/test_agents.py
pytest tests/test_services.py
```

## 🚀 Deployment

### Backend Deployment (Render/Railway)
1. Connect your repository to Render or Railway
2. Set environment variables in the platform
3. Deploy the backend service

### Frontend Deployment (Streamlit Cloud)
1. Push your code to GitHub
2. Connect to Streamlit Cloud
3. Deploy the frontend application

## 🔒 Security Considerations

- Store API keys securely using environment variables
- Implement rate limiting for API endpoints
- Add authentication for production use
- Validate and sanitize all user inputs
- Use HTTPS in production

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Emergency Information

**Important**: This application is for assistance purposes only. In case of a real emergency, always call your local emergency services (911 in the US) immediately.

### Emergency Numbers
- **Police**: 911
- **Fire**: 911
- **Medical**: 911
- **Poison Control**: 1-800-222-1222
- **Suicide Prevention**: 988

## 📞 Support

For technical support or questions about the LifeLine Agent, please open an issue in the repository or contact the development team.

---

**Stay Safe! 🚨**

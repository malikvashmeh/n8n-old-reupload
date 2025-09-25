import os
from typing import Optional

class Settings:
    # API Keys
    GOOGLE_MAPS_API_KEY: Optional[str] = os.getenv("GOOGLE_MAPS_API_KEY")
    OPENWEATHER_API_KEY: Optional[str] = os.getenv("OPENWEATHER_API_KEY")
    NEWS_API_KEY: Optional[str] = os.getenv("NEWS_API_KEY")
    HEALTH_API_KEY: Optional[str] = os.getenv("HEALTH_API_KEY")
    
    # Twilio Configuration
    TWILIO_ACCOUNT_SID: Optional[str] = os.getenv("TWILIO_ACCOUNT_SID")
    TWILIO_AUTH_TOKEN: Optional[str] = os.getenv("TWILIO_AUTH_TOKEN")
    TWILIO_PHONE_NUMBER: Optional[str] = os.getenv("TWILIO_PHONE_NUMBER")
    
    # Application Settings
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
    API_PORT: int = int(os.getenv("API_PORT", "8000"))
    
    # Emergency Settings
    DEFAULT_EMERGENCY_NUMBERS = {
        "police": "911",
        "fire": "911",
        "medical": "911",
        "poison_control": "1-800-222-1222",
        "suicide_prevention": "988"
    }
    
    # Service URLs
    GOOGLE_MAPS_BASE_URL = "https://maps.googleapis.com/maps/api"
    OPENWEATHER_BASE_URL = "https://api.openweathermap.org/data/2.5"
    NEWS_API_BASE_URL = "https://newsapi.org/v2"
    FDA_API_BASE_URL = "https://api.fda.gov"

settings = Settings()

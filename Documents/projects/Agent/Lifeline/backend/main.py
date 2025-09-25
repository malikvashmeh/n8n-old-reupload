from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, Any
import uvicorn
from agents.emergency_agent import EmergencyAgent
from services.maps_api import MapsService
from services.weather_api import WeatherService
from services.news_api import NewsService
from services.health_api import HealthService
from services.comms_api import CommunicationService

app = FastAPI(title="LifeLine Agent API", version="1.0.0")

# CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
maps_service = MapsService()
weather_service = WeatherService()
news_service = NewsService()
health_service = HealthService()
comms_service = CommunicationService()
emergency_agent = EmergencyAgent(maps_service, weather_service, news_service, health_service, comms_service)

# Request/Response Models
class EmergencyRequest(BaseModel):
    message: str
    location: Optional[str] = None
    emergency_type: Optional[str] = None
    user_phone: Optional[str] = None

class EmergencyResponse(BaseModel):
    response: str
    services: Optional[Dict[str, Any]] = None
    alerts: Optional[Dict[str, Any]] = None
    actions_taken: list

class HealthRequest(BaseModel):
    query: str
    location: Optional[str] = None

class CommunicationRequest(BaseModel):
    message: str
    phone_numbers: list
    emergency: bool = False

# API Endpoints
@app.get("/")
async def root():
    return {"message": "LifeLine Agent API - Emergency Assistance System"}

@app.post("/emergency", response_model=EmergencyResponse)
async def handle_emergency(request: EmergencyRequest):
    """Main emergency assistance endpoint"""
    try:
        response = await emergency_agent.process_emergency(
            message=request.message,
            location=request.location,
            emergency_type=request.emergency_type,
            user_phone=request.user_phone
        )
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/alerts")
async def get_alerts(location: str = "current"):
    """Get weather and disaster alerts for location"""
    try:
        weather_alerts = await weather_service.get_weather_alerts(location)
        news_alerts = await news_service.get_emergency_news(location)
        return {
            "weather": weather_alerts,
            "news": news_alerts
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/nearby-services")
async def get_nearby_services(location: str, service_type: str = "emergency"):
    """Get nearby emergency services"""
    try:
        services = await maps_service.find_nearby_services(location, service_type)
        return services
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/health-query")
async def health_query(request: HealthRequest):
    """Get health and first aid information"""
    try:
        response = await health_service.get_health_info(request.query, request.location)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/send-alert")
async def send_alert(request: CommunicationRequest):
    """Send emergency alert to contacts"""
    try:
        result = await comms_service.send_emergency_alert(
            message=request.message,
            phone_numbers=request.phone_numbers,
            emergency=request.emergency
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "LifeLine Agent API"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

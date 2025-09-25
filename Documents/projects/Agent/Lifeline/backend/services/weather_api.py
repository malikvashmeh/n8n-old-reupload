import httpx
import os
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta

class WeatherService:
    def __init__(self):
        self.api_key = os.getenv('OPENWEATHER_API_KEY', '')
        self.base_url = "https://api.openweathermap.org/data/2.5"
    
    async def get_weather_alerts(self, location: str = "current") -> Dict[str, Any]:
        """Get weather alerts and current conditions"""
        if not self.api_key:
            return self._get_mock_weather_alerts()
        
        try:
            # Get coordinates for location
            coords = await self._get_coordinates(location)
            if not coords:
                return {"error": "Could not determine location"}
            
            # Get current weather
            current_weather = await self._get_current_weather(coords)
            
            # Get weather alerts
            alerts = await self._get_weather_alerts_data(coords)
            
            return {
                "current": current_weather,
                "alerts": alerts,
                "location": location,
                "timestamp": datetime.now().isoformat()
            }
        
        except Exception as e:
            return {"error": f"Weather service error: {str(e)}"}
    
    async def _get_coordinates(self, location: str) -> Optional[Dict[str, float]]:
        """Get coordinates for location"""
        if location == "current":
            return {"lat": 40.7128, "lng": -74.0060}  # Default to NYC
        
        # Simple geocoding - in production, use proper geocoding service
        return {"lat": 40.7128, "lng": -74.0060}
    
    async def _get_current_weather(self, coords: Dict[str, float]) -> Dict[str, Any]:
        """Get current weather conditions"""
        url = f"{self.base_url}/weather"
        params = {
            "lat": coords["lat"],
            "lon": coords["lng"],
            "appid": self.api_key,
            "units": "metric"
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.get(url, params=params)
            data = response.json()
            
            return {
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "description": data["weather"][0]["description"],
                "wind_speed": data["wind"]["speed"],
                "visibility": data.get("visibility", 0) / 1000,  # Convert to km
                "pressure": data["main"]["pressure"]
            }
    
    async def _get_weather_alerts_data(self, coords: Dict[str, float]) -> List[Dict[str, Any]]:
        """Get weather alerts for location"""
        url = f"{self.base_url}/onecall"
        params = {
            "lat": coords["lat"],
            "lon": coords["lng"],
            "appid": self.api_key,
            "exclude": "minutely,hourly,daily"
        }
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params)
                data = response.json()
                
                alerts = []
                if "alerts" in data:
                    for alert in data["alerts"]:
                        alerts.append({
                            "event": alert["event"],
                            "description": alert["description"],
                            "start": alert["start"],
                            "end": alert["end"],
                            "severity": alert.get("severity", "unknown")
                        })
                
                return alerts
        except Exception:
            return []
    
    def _get_mock_weather_alerts(self) -> Dict[str, Any]:
        """Return mock weather data when API key is not available"""
        return {
            "current": {
                "temperature": 22,
                "feels_like": 25,
                "humidity": 65,
                "description": "partly cloudy",
                "wind_speed": 5.2,
                "visibility": 10,
                "pressure": 1013
            },
            "alerts": [
                {
                    "event": "Heat Advisory",
                    "description": "High temperatures expected. Stay hydrated and avoid prolonged outdoor activities.",
                    "start": datetime.now().isoformat(),
                    "end": (datetime.now() + timedelta(hours=24)).isoformat(),
                    "severity": "moderate"
                }
            ],
            "location": "current",
            "timestamp": datetime.now().isoformat(),
            "note": "Mock data - API key not configured"
        }
    
    async def get_weather_forecast(self, location: str, days: int = 5) -> Dict[str, Any]:
        """Get weather forecast for specified days"""
        if not self.api_key:
            return {"error": "API key not configured"}
        
        try:
            coords = await self._get_coordinates(location)
            if not coords:
                return {"error": "Could not determine location"}
            
            url = f"{self.base_url}/forecast"
            params = {
                "lat": coords["lat"],
                "lon": coords["lng"],
                "appid": self.api_key,
                "units": "metric"
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params)
                data = response.json()
                
                # Process forecast data
                forecast = []
                for item in data["list"][:days * 8]:  # 8 forecasts per day
                    forecast.append({
                        "datetime": item["dt_txt"],
                        "temperature": item["main"]["temp"],
                        "description": item["weather"][0]["description"],
                        "precipitation": item.get("rain", {}).get("3h", 0)
                    })
                
                return {"forecast": forecast, "location": location}
        
        except Exception as e:
            return {"error": f"Forecast error: {str(e)}"}

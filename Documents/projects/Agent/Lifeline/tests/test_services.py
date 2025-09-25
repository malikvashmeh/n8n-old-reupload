import pytest
import sys
import os

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

from services.maps_api import MapsService
from services.weather_api import WeatherService
from services.news_api import NewsService
from services.health_api import HealthService
from services.comms_api import CommunicationService

class TestMapsService:
    def test_mock_services(self):
        service = MapsService()
        result = service._get_mock_services("hospital")
        
        assert "places" in result
        assert "count" in result
        assert len(result["places"]) > 0
        assert result["places"][0]["name"] == "City General Hospital"

class TestWeatherService:
    def test_mock_weather_alerts(self):
        service = WeatherService()
        result = service._get_mock_weather_alerts()
        
        assert "current" in result
        assert "alerts" in result
        assert "location" in result
        assert "timestamp" in result
        assert result["current"]["temperature"] == 22

class TestNewsService:
    def test_mock_news(self):
        service = NewsService()
        result = service._get_mock_news()
        
        assert "articles" in result
        assert "count" in result
        assert len(result["articles"]) > 0
        assert "title" in result["articles"][0]

class TestHealthService:
    def test_classify_health_query(self):
        service = HealthService()
        
        assert service._classify_health_query("first aid for burns") == "first_aid"
        assert service._classify_health_query("medicine for headache") == "medication"
        assert service._classify_health_query("chest pain symptoms") == "symptoms"
        assert service._classify_health_query("emergency situation") == "emergency"
        assert service._classify_health_query("general health question") == "general"

class TestCommunicationService:
    def test_validate_phone_number(self):
        service = CommunicationService()
        
        assert service.validate_phone_number("123-456-7890") == True
        assert service.validate_phone_number("(123) 456-7890") == True
        assert service.validate_phone_number("invalid") == False
    
    def test_mock_alert_result(self):
        service = CommunicationService()
        result = service._get_mock_alert_result("Test message", ["123-456-7890"])
        
        assert result["success"] == True
        assert result["total_sent"] == 1
        assert len(result["results"]) == 1
        assert result["results"][0]["status"] == "sent"

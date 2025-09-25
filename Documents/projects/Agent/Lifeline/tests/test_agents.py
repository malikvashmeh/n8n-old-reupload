import pytest
import sys
import os

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

from agents.emergency_agent import EmergencyAgent
from agents.utils import extract_location_from_text, validate_phone_number

class TestEmergencyAgent:
    def test_emergency_classification(self):
        agent = EmergencyAgent(None, None, None, None, None)
        
        # Test medical emergency
        assert agent._classify_emergency("I'm having a heart attack") == "medical"
        assert agent._classify_emergency("Someone is bleeding") == "medical"
        
        # Test fire emergency
        assert agent._classify_emergency("There's a fire in the building") == "fire"
        assert agent._classify_emergency("I see smoke") == "fire"
        
        # Test police emergency
        assert agent._classify_emergency("I was robbed") == "police"
        assert agent._classify_emergency("There's a suspicious person") == "police"
        
        # Test weather emergency
        assert agent._classify_emergency("There's a tornado coming") == "weather"
        assert agent._classify_emergency("Flood warning") == "weather"
        
        # Test general emergency
        assert agent._classify_emergency("I need help") == "general"
        assert agent._classify_emergency("Emergency situation") == "general"

class TestUtils:
    def test_extract_location_from_text(self):
        assert extract_location_from_text("I'm in New York") == "New York"
        assert extract_location_from_text("At 123 Main St") == "123 Main St"
        assert extract_location_from_text("Near Central Park") == "Central Park"
        assert extract_location_from_text("No location here") == "current"
    
    def test_validate_phone_number(self):
        assert validate_phone_number("123-456-7890") == True
        assert validate_phone_number("(123) 456-7890") == True
        assert validate_phone_number("+1-123-456-7890") == True
        assert validate_phone_number("1234567890") == True
        assert validate_phone_number("invalid") == False
        assert validate_phone_number("") == False

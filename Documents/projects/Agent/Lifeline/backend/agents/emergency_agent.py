import re
from typing import Dict, Any, List, Optional
from datetime import datetime

class EmergencyAgent:
    def __init__(self, maps_service, weather_service, news_service, health_service, comms_service):
        self.maps_service = maps_service
        self.weather_service = weather_service
        self.news_service = news_service
        self.health_service = health_service
        self.comms_service = comms_service
        
        # Emergency keywords and their corresponding actions
        self.emergency_patterns = {
            'medical': ['heart attack', 'stroke', 'bleeding', 'unconscious', 'choking', 'seizure', 'injury', 'accident'],
            'fire': ['fire', 'smoke', 'burning', 'flame', 'explosion'],
            'police': ['robbery', 'robbed', 'theft', 'assault', 'violence', 'threat', 'danger', 'suspicious'],
            'weather': ['tornado', 'hurricane', 'flood', 'storm', 'earthquake', 'tsunami'],
            'general': ['help', 'emergency', 'urgent', 'danger', 'crisis', 'sos']
        }
    
    async def process_emergency(self, message: str, location: Optional[str] = None, 
                              emergency_type: Optional[str] = None, user_phone: Optional[str] = None) -> Dict[str, Any]:
        """Main emergency processing function"""
        actions_taken = []
        response_parts = []
        
        # Determine emergency type if not provided
        if not emergency_type:
            emergency_type = self._classify_emergency(message)
        
        # Get current location if not provided
        if not location:
            location = "current"  # Will be handled by services
        
        # Process based on emergency type
        if emergency_type == 'medical':
            response_parts.append("🚨 MEDICAL EMERGENCY DETECTED")
            response_parts.append("Calling emergency services and providing first aid guidance...")
            
            # Get nearby hospitals
            hospitals = await self.maps_service.find_nearby_services(location, "hospital")
            actions_taken.append("Located nearby hospitals")
            
            # Get first aid information
            health_info = await self.health_service.get_health_info("emergency first aid", location)
            actions_taken.append("Retrieved first aid information")
            
            # Send emergency alert if phone provided
            if user_phone:
                await self.comms_service.send_emergency_alert(
                    f"MEDICAL EMERGENCY: {message}",
                    [user_phone],
                    emergency=True
                )
                actions_taken.append("Sent emergency alert to contacts")
            
            return {
                "response": "\n".join(response_parts),
                "services": {"hospitals": hospitals},
                "alerts": {"health_info": health_info},
                "actions_taken": actions_taken
            }
        
        elif emergency_type == 'fire':
            response_parts.append("🔥 FIRE EMERGENCY DETECTED")
            response_parts.append("Calling fire department and providing safety guidance...")
            
            # Get fire department locations
            fire_services = await self.maps_service.find_nearby_services(location, "fire_station")
            actions_taken.append("Located nearby fire stations")
            
            # Get fire safety information
            safety_info = await self.health_service.get_health_info("fire safety evacuation", location)
            actions_taken.append("Retrieved fire safety information")
            
            return {
                "response": "\n".join(response_parts),
                "services": {"fire_stations": fire_services},
                "alerts": {"safety_info": safety_info},
                "actions_taken": actions_taken
            }
        
        elif emergency_type == 'police':
            response_parts.append("🚔 POLICE EMERGENCY DETECTED")
            response_parts.append("Calling police and providing safety guidance...")
            
            # Get police stations
            police_services = await self.maps_service.find_nearby_services(location, "police")
            actions_taken.append("Located nearby police stations")
            
            return {
                "response": "\n".join(response_parts),
                "services": {"police_stations": police_services},
                "alerts": None,
                "actions_taken": actions_taken
            }
        
        elif emergency_type == 'weather':
            response_parts.append("🌪️ WEATHER EMERGENCY DETECTED")
            response_parts.append("Checking weather alerts and providing safety guidance...")
            
            # Get weather alerts
            weather_alerts = await self.weather_service.get_weather_alerts(location)
            actions_taken.append("Retrieved weather alerts")
            
            # Get emergency shelters
            shelters = await self.maps_service.find_nearby_services(location, "emergency_shelter")
            actions_taken.append("Located emergency shelters")
            
            return {
                "response": "\n".join(response_parts),
                "services": {"shelters": shelters},
                "alerts": {"weather": weather_alerts},
                "actions_taken": actions_taken
            }
        
        else:  # General emergency
            response_parts.append("🚨 EMERGENCY DETECTED")
            response_parts.append("Providing comprehensive emergency assistance...")
            
            # Get all emergency services
            all_services = await self.maps_service.find_nearby_services(location, "emergency")
            actions_taken.append("Located all emergency services")
            
            # Get current alerts
            weather_alerts = await self.weather_service.get_weather_alerts(location)
            news_alerts = await self.news_service.get_emergency_news(location)
            actions_taken.append("Retrieved current alerts")
            
            return {
                "response": "\n".join(response_parts),
                "services": all_services,
                "alerts": {"weather": weather_alerts, "news": news_alerts},
                "actions_taken": actions_taken
            }
    
    def _classify_emergency(self, message: str) -> str:
        """Classify the type of emergency based on message content"""
        message_lower = message.lower()
        
        for emergency_type, keywords in self.emergency_patterns.items():
            if any(keyword in message_lower for keyword in keywords):
                return emergency_type
        
        return 'general'
    
    async def get_emergency_contacts(self, location: str) -> Dict[str, Any]:
        """Get emergency contact numbers for the location"""
        # This would typically integrate with a database or API
        # For now, return standard emergency numbers
        return {
            "police": "911",
            "fire": "911", 
            "medical": "911",
            "poison_control": "1-800-222-1222",
            "suicide_prevention": "988"
        }

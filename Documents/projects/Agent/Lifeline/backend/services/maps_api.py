import httpx
import os
from typing import Dict, List, Any, Optional

class MapsService:
    def __init__(self):
        self.api_key = os.getenv('GOOGLE_MAPS_API_KEY', '')
        self.base_url = "https://maps.googleapis.com/maps/api"
    
    async def find_nearby_services(self, location: str, service_type: str = "emergency") -> Dict[str, Any]:
        """Find nearby emergency services"""
        if not self.api_key:
            return self._get_mock_services(service_type)
        
        try:
            # Map service types to Google Places types
            place_types = {
                "hospital": "hospital",
                "police": "police",
                "fire_station": "fire_station",
                "pharmacy": "pharmacy",
                "emergency": "hospital|police|fire_station"
            }
            
            place_type = place_types.get(service_type, "hospital")
            
            # Get coordinates for location
            coords = await self._get_coordinates(location)
            if not coords:
                return {"error": "Could not determine location"}
            
            # Search for places
            url = f"{self.base_url}/place/nearbysearch/json"
            params = {
                "location": f"{coords['lat']},{coords['lng']}",
                "radius": 5000,  # 5km radius
                "type": place_type,
                "key": self.api_key
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params)
                data = response.json()
                
                if data["status"] == "OK":
                    return self._format_places_data(data["results"])
                else:
                    return {"error": f"API Error: {data.get('error_message', 'Unknown error')}"}
        
        except Exception as e:
            return {"error": f"Service error: {str(e)}"}
    
    async def _get_coordinates(self, location: str) -> Optional[Dict[str, float]]:
        """Get coordinates for a location"""
        if location == "current":
            # In a real app, you'd get this from the user's device
            return {"lat": 40.7128, "lng": -74.0060}  # Default to NYC
        
        try:
            url = f"{self.base_url}/geocode/json"
            params = {"address": location, "key": self.api_key}
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params)
                data = response.json()
                
                if data["status"] == "OK" and data["results"]:
                    location_data = data["results"][0]["geometry"]["location"]
                    return {
                        "lat": location_data["lat"],
                        "lng": location_data["lng"]
                    }
        except Exception:
            pass
        
        return None
    
    def _format_places_data(self, places: List[Dict]) -> Dict[str, Any]:
        """Format places data for response"""
        formatted_places = []
        
        for place in places[:10]:  # Limit to 10 results
            formatted_place = {
                "name": place.get("name", "Unknown"),
                "address": place.get("vicinity", "Address not available"),
                "rating": place.get("rating", 0),
                "types": place.get("types", []),
                "place_id": place.get("place_id", "")
            }
            
            if "geometry" in place and "location" in place["geometry"]:
                formatted_place["coordinates"] = {
                    "lat": place["geometry"]["location"]["lat"],
                    "lng": place["geometry"]["location"]["lng"]
                }
            
            formatted_places.append(formatted_place)
        
        return {"places": formatted_places, "count": len(formatted_places)}
    
    def _get_mock_services(self, service_type: str) -> Dict[str, Any]:
        """Return mock data when API key is not available"""
        mock_data = {
            "hospital": [
                {
                    "name": "City General Hospital",
                    "address": "123 Main St, City, State",
                    "rating": 4.2,
                    "types": ["hospital", "health"],
                    "coordinates": {"lat": 40.7128, "lng": -74.0060}
                }
            ],
            "police": [
                {
                    "name": "Central Police Station",
                    "address": "456 Police Ave, City, State",
                    "rating": 4.0,
                    "types": ["police", "establishment"],
                    "coordinates": {"lat": 40.7589, "lng": -73.9851}
                }
            ],
            "fire_station": [
                {
                    "name": "Fire Station #1",
                    "address": "789 Fire St, City, State",
                    "rating": 4.5,
                    "types": ["fire_station", "establishment"],
                    "coordinates": {"lat": 40.7505, "lng": -73.9934}
                }
            ]
        }
        
        return {
            "places": mock_data.get(service_type, []),
            "count": len(mock_data.get(service_type, [])),
            "note": "Mock data - API key not configured"
        }

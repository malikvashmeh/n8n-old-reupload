import httpx
import os
from typing import Dict, List, Any, Optional
import json

class HealthService:
    def __init__(self):
        self.api_key = os.getenv('HEALTH_API_KEY', '')
        self.base_url = "https://api.fda.gov"
    
    async def get_health_info(self, query: str, location: Optional[str] = None) -> Dict[str, Any]:
        """Get health information and first aid guidance"""
        try:
            # Classify the query type
            query_type = self._classify_health_query(query)
            
            if query_type == "first_aid":
                return await self._get_first_aid_info(query)
            elif query_type == "medication":
                return await self._get_medication_info(query)
            elif query_type == "symptoms":
                return await self._get_symptom_info(query)
            elif query_type == "emergency":
                return await self._get_emergency_guidance(query)
            else:
                return await self._get_general_health_info(query)
        
        except Exception as e:
            return {"error": f"Health service error: {str(e)}"}
    
    def _classify_health_query(self, query: str) -> str:
        """Classify the type of health query"""
        query_lower = query.lower()
        
        first_aid_keywords = ["first aid", "cpr", "bleeding", "choking", "burns", "fracture"]
        medication_keywords = ["medicine", "drug", "pill", "medication", "prescription"]
        symptom_keywords = ["symptoms", "pain", "fever", "headache", "nausea", "dizziness"]
        emergency_keywords = ["emergency", "urgent", "critical", "life threatening"]
        
        if any(keyword in query_lower for keyword in emergency_keywords):
            return "emergency"
        elif any(keyword in query_lower for keyword in first_aid_keywords):
            return "first_aid"
        elif any(keyword in query_lower for keyword in medication_keywords):
            return "medication"
        elif any(keyword in query_lower for keyword in symptom_keywords):
            return "symptoms"
        else:
            return "general"
    
    async def _get_first_aid_info(self, query: str) -> Dict[str, Any]:
        """Get first aid information"""
        first_aid_guide = {
            "cpr": {
                "title": "CPR (Cardiopulmonary Resuscitation)",
                "steps": [
                    "Check for responsiveness and breathing",
                    "Call emergency services (911)",
                    "Position hands on center of chest",
                    "Push hard and fast (100-120 compressions per minute)",
                    "Give 2 rescue breaths after every 30 compressions",
                    "Continue until help arrives or person recovers"
                ],
                "important_notes": [
                    "Use proper hand placement",
                    "Allow chest to fully recoil between compressions",
                    "Switch with another person every 2 minutes if possible"
                ]
            },
            "bleeding": {
                "title": "Bleeding Control",
                "steps": [
                    "Apply direct pressure with clean cloth or bandage",
                    "Elevate the injured area above heart level",
                    "Apply pressure to pressure points if needed",
                    "Do not remove objects that are stuck in wound",
                    "Seek medical attention for severe bleeding"
                ],
                "important_notes": [
                    "Wear gloves if available",
                    "Do not remove embedded objects",
                    "Apply pressure for at least 5 minutes"
                ]
            },
            "choking": {
                "title": "Choking Response",
                "steps": [
                    "Ask 'Are you choking?'",
                    "If person can cough or speak, encourage coughing",
                    "If person cannot speak, perform Heimlich maneuver",
                    "Stand behind person, place hands above navel",
                    "Give quick upward thrusts",
                    "Call 911 if person becomes unconscious"
                ],
                "important_notes": [
                    "Different technique for pregnant women and children",
                    "If person becomes unconscious, start CPR",
                    "Seek medical attention after successful rescue"
                ]
            }
        }
        
        # Find relevant first aid info
        query_lower = query.lower()
        for key, info in first_aid_guide.items():
            if key in query_lower or any(word in query_lower for word in key.split()):
                return {
                    "type": "first_aid",
                    "info": info,
                    "timestamp": "2024-01-01T00:00:00Z"
                }
        
        # Default first aid info
        return {
            "type": "first_aid",
            "info": {
                "title": "General First Aid",
                "steps": [
                    "Assess the situation for safety",
                    "Call emergency services if needed",
                    "Provide basic life support",
                    "Control bleeding if present",
                    "Keep person comfortable and warm",
                    "Monitor vital signs until help arrives"
                ],
                "important_notes": [
                    "Always prioritize your own safety",
                    "Call 911 for any serious injury",
                    "Stay with the person until help arrives"
                ]
            },
            "timestamp": "2024-01-01T00:00:00Z"
        }
    
    async def _get_medication_info(self, query: str) -> Dict[str, Any]:
        """Get medication information"""
        return {
            "type": "medication",
            "info": {
                "title": "Medication Information",
                "message": "For specific medication information, consult your pharmacist or healthcare provider.",
                "general_guidelines": [
                    "Always read medication labels carefully",
                    "Follow prescribed dosages exactly",
                    "Be aware of potential side effects",
                    "Store medications properly",
                    "Never share prescription medications"
                ],
                "emergency_contact": "Poison Control: 1-800-222-1222"
            },
            "timestamp": "2024-01-01T00:00:00Z"
        }
    
    async def _get_symptom_info(self, query: str) -> Dict[str, Any]:
        """Get symptom information"""
        return {
            "type": "symptoms",
            "info": {
                "title": "Symptom Assessment",
                "message": "This is not a substitute for professional medical advice. Consult a healthcare provider for proper diagnosis.",
                "general_guidelines": [
                    "Monitor symptoms closely",
                    "Note when symptoms started",
                    "Track severity and frequency",
                    "Seek medical attention for severe or worsening symptoms",
                    "Call 911 for life-threatening symptoms"
                ],
                "warning_signs": [
                    "Severe chest pain",
                    "Difficulty breathing",
                    "Loss of consciousness",
                    "Severe bleeding",
                    "Signs of stroke (F.A.S.T.)"
                ]
            },
            "timestamp": "2024-01-01T00:00:00Z"
        }
    
    async def _get_emergency_guidance(self, query: str) -> Dict[str, Any]:
        """Get emergency guidance"""
        return {
            "type": "emergency",
            "info": {
                "title": "Emergency Response",
                "immediate_actions": [
                    "Call 911 immediately",
                    "Stay calm and assess the situation",
                    "Ensure your own safety first",
                    "Provide basic life support if trained",
                    "Gather important information for responders"
                ],
                "emergency_numbers": {
                    "police": "911",
                    "fire": "911",
                    "medical": "911",
                    "poison_control": "1-800-222-1222",
                    "suicide_prevention": "988"
                },
                "important_notes": [
                    "Time is critical in emergencies",
                    "Provide clear, accurate information to dispatchers",
                    "Follow dispatcher instructions",
                    "Stay on the line until told to hang up"
                ]
            },
            "timestamp": "2024-01-01T00:00:00Z"
        }
    
    async def _get_general_health_info(self, query: str) -> Dict[str, Any]:
        """Get general health information"""
        return {
            "type": "general",
            "info": {
                "title": "General Health Information",
                "message": "For specific health concerns, consult with a healthcare professional.",
                "general_guidelines": [
                    "Maintain regular check-ups",
                    "Follow a healthy lifestyle",
                    "Stay informed about health topics",
                    "Know your family medical history",
                    "Keep emergency contacts updated"
                ],
                "resources": [
                    "Your primary care physician",
                    "Local emergency services",
                    "Health department",
                    "Medical emergency services"
                ]
            },
            "timestamp": "2024-01-01T00:00:00Z"
        }

import httpx
import os
from typing import Dict, List, Any, Optional
from twilio.rest import Client
from twilio.base.exceptions import TwilioException

class CommunicationService:
    def __init__(self):
        self.twilio_account_sid = os.getenv('TWILIO_ACCOUNT_SID', '')
        self.twilio_auth_token = os.getenv('TWILIO_AUTH_TOKEN', '')
        self.twilio_phone_number = os.getenv('TWILIO_PHONE_NUMBER', '')
        
        if self.twilio_account_sid and self.twilio_auth_token:
            self.client = Client(self.twilio_account_sid, self.twilio_auth_token)
        else:
            self.client = None
    
    async def send_emergency_alert(self, message: str, phone_numbers: List[str], 
                                 emergency: bool = True) -> Dict[str, Any]:
        """Send emergency alert to multiple phone numbers"""
        if not self.client:
            return self._get_mock_alert_result(message, phone_numbers)
        
        try:
            results = []
            success_count = 0
            
            for phone_number in phone_numbers:
                try:
                    # Format message for emergency
                    if emergency:
                        formatted_message = f"🚨 EMERGENCY ALERT 🚨\n\n{message}\n\nSent via LifeLine Agent"
                    else:
                        formatted_message = f"LifeLine Update: {message}"
                    
                    # Send SMS
                    message_obj = self.client.messages.create(
                        body=formatted_message,
                        from_=self.twilio_phone_number,
                        to=phone_number
                    )
                    
                    results.append({
                        "phone_number": phone_number,
                        "status": "sent",
                        "message_sid": message_obj.sid,
                        "error": None
                    })
                    success_count += 1
                
                except TwilioException as e:
                    results.append({
                        "phone_number": phone_number,
                        "status": "failed",
                        "message_sid": None,
                        "error": str(e)
                    })
            
            return {
                "success": True,
                "total_sent": success_count,
                "total_attempted": len(phone_numbers),
                "results": results,
                "message": message
            }
        
        except Exception as e:
            return {
                "success": False,
                "error": f"Communication service error: {str(e)}",
                "total_sent": 0,
                "total_attempted": len(phone_numbers)
            }
    
    async def send_whatsapp_message(self, message: str, phone_numbers: List[str]) -> Dict[str, Any]:
        """Send WhatsApp message (requires WhatsApp Business API)"""
        if not self.client:
            return self._get_mock_whatsapp_result(message, phone_numbers)
        
        try:
            results = []
            success_count = 0
            
            for phone_number in phone_numbers:
                try:
                    # Format phone number for WhatsApp (add whatsapp: prefix)
                    whatsapp_number = f"whatsapp:{phone_number}"
                    from_whatsapp = f"whatsapp:{self.twilio_phone_number}"
                    
                    message_obj = self.client.messages.create(
                        body=message,
                        from_=from_whatsapp,
                        to=whatsapp_number
                    )
                    
                    results.append({
                        "phone_number": phone_number,
                        "status": "sent",
                        "message_sid": message_obj.sid,
                        "error": None
                    })
                    success_count += 1
                
                except TwilioException as e:
                    results.append({
                        "phone_number": phone_number,
                        "status": "failed",
                        "message_sid": None,
                        "error": str(e)
                    })
            
            return {
                "success": True,
                "total_sent": success_count,
                "total_attempted": len(phone_numbers),
                "results": results,
                "message": message
            }
        
        except Exception as e:
            return {
                "success": False,
                "error": f"WhatsApp service error: {str(e)}",
                "total_sent": 0,
                "total_attempted": len(phone_numbers)
            }
    
    async def send_safety_update(self, message: str, phone_numbers: List[str]) -> Dict[str, Any]:
        """Send safety update message"""
        return await self.send_emergency_alert(message, phone_numbers, emergency=False)
    
    def _get_mock_alert_result(self, message: str, phone_numbers: List[str]) -> Dict[str, Any]:
        """Return mock alert result when Twilio is not configured"""
        return {
            "success": True,
            "total_sent": len(phone_numbers),
            "total_attempted": len(phone_numbers),
            "results": [
                {
                    "phone_number": phone,
                    "status": "sent",
                    "message_sid": f"mock_{i}",
                    "error": None
                }
                for i, phone in enumerate(phone_numbers)
            ],
            "message": message,
            "note": "Mock data - Twilio not configured"
        }
    
    def _get_mock_whatsapp_result(self, message: str, phone_numbers: List[str]) -> Dict[str, Any]:
        """Return mock WhatsApp result when Twilio is not configured"""
        return {
            "success": True,
            "total_sent": len(phone_numbers),
            "total_attempted": len(phone_numbers),
            "results": [
                {
                    "phone_number": phone,
                    "status": "sent",
                    "message_sid": f"whatsapp_mock_{i}",
                    "error": None
                }
                for i, phone in enumerate(phone_numbers)
            ],
            "message": message,
            "note": "Mock data - WhatsApp Business API not configured"
        }
    
    def validate_phone_number(self, phone_number: str) -> bool:
        """Validate phone number format"""
        import re
        # Basic phone number validation
        phone_pattern = r'^\+?1?[-.\s]?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}$'
        return bool(re.match(phone_pattern, phone_number))
    
    async def get_delivery_status(self, message_sid: str) -> Dict[str, Any]:
        """Get delivery status of a sent message"""
        if not self.client:
            return {"error": "Twilio not configured"}
        
        try:
            message = self.client.messages(message_sid).fetch()
            return {
                "message_sid": message_sid,
                "status": message.status,
                "date_sent": message.date_sent.isoformat() if message.date_sent else None,
                "error_code": message.error_code,
                "error_message": message.error_message
            }
        except TwilioException as e:
            return {"error": str(e)}

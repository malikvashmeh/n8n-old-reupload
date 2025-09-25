import re
from typing import List, Dict, Any
from datetime import datetime

def extract_location_from_text(text: str) -> str:
    """Extract location information from text"""
    # Simple location extraction - can be enhanced with NLP
    text = text.strip()
    
    # Try different patterns
    if text.lower().startswith("i'm in "):
        return text[7:]
    elif text.lower().startswith("in "):
        return text[3:]
    elif text.lower().startswith("at "):
        return text[3:]
    elif text.lower().startswith("near "):
        return text[5:]
    
    # Fallback to regex patterns
    location_patterns = [
        r'in\s+(.+)',
        r'at\s+(.+)',
        r'near\s+(.+)',
        r'([A-Za-z\s,]+),\s*([A-Za-z]{2})',  # City, State format
    ]
    
    for pattern in location_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(1).strip()
    
    return "current"

def format_emergency_response(response_type: str, data: Dict[str, Any]) -> str:
    """Format emergency response for display"""
    if response_type == "medical":
        return f"🚨 Medical Emergency: {data.get('message', '')}"
    elif response_type == "fire":
        return f"🔥 Fire Emergency: {data.get('message', '')}"
    elif response_type == "police":
        return f"🚔 Police Emergency: {data.get('message', '')}"
    else:
        return f"🚨 Emergency: {data.get('message', '')}"

def validate_phone_number(phone: str) -> bool:
    """Validate phone number format"""
    phone_pattern = r'^\+?1?[-.\s]?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}$'
    return bool(re.match(phone_pattern, phone))

def sanitize_input(text: str) -> str:
    """Sanitize user input"""
    # Remove potentially harmful characters
    return re.sub(r'[<>"\']', '', text.strip())

def get_timestamp() -> str:
    """Get current timestamp"""
    return datetime.now().isoformat()

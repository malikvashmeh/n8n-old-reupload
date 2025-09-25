import httpx
import os
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta

class NewsService:
    def __init__(self):
        self.api_key = os.getenv('NEWS_API_KEY', '')
        self.base_url = "https://newsapi.org/v2"
    
    async def get_emergency_news(self, location: str = "current") -> Dict[str, Any]:
        """Get emergency and safety-related news for location"""
        if not self.api_key:
            return self._get_mock_news()
        
        try:
            # Search for emergency-related news
            emergency_keywords = [
                "emergency", "disaster", "accident", "fire", "flood", 
                "earthquake", "storm", "evacuation", "alert", "warning"
            ]
            
            all_news = []
            
            for keyword in emergency_keywords:
                news_data = await self._search_news(keyword, location)
                if news_data and "articles" in news_data:
                    all_news.extend(news_data["articles"])
            
            # Remove duplicates and sort by date
            unique_news = self._deduplicate_news(all_news)
            recent_news = sorted(unique_news, 
                               key=lambda x: x.get("publishedAt", ""), 
                               reverse=True)[:10]
            
            return {
                "articles": recent_news,
                "location": location,
                "count": len(recent_news),
                "timestamp": datetime.now().isoformat()
            }
        
        except Exception as e:
            return {"error": f"News service error: {str(e)}"}
    
    async def _search_news(self, keyword: str, location: str) -> Optional[Dict[str, Any]]:
        """Search for news articles"""
        url = f"{self.base_url}/everything"
        params = {
            "q": f"{keyword} {location}",
            "apiKey": self.api_key,
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": 5
        }
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params)
                return response.json()
        except Exception:
            return None
    
    def _deduplicate_news(self, news_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove duplicate news articles"""
        seen_titles = set()
        unique_news = []
        
        for article in news_list:
            title = article.get("title", "")
            if title and title not in seen_titles:
                seen_titles.add(title)
                unique_news.append(article)
        
        return unique_news
    
    def _get_mock_news(self) -> Dict[str, Any]:
        """Return mock news data when API key is not available"""
        return {
            "articles": [
                {
                    "title": "Local Emergency Services Respond to Downtown Incident",
                    "description": "Emergency services are currently responding to an incident in the downtown area. Residents are advised to avoid the area.",
                    "url": "https://example.com/news1",
                    "publishedAt": datetime.now().isoformat(),
                    "source": {"name": "Local News"}
                },
                {
                    "title": "Weather Alert: Severe Storm Warning",
                    "description": "A severe storm warning has been issued for the region. Residents should prepare for heavy rain and strong winds.",
                    "url": "https://example.com/news2",
                    "publishedAt": (datetime.now() - timedelta(hours=2)).isoformat(),
                    "source": {"name": "Weather Service"}
                }
            ],
            "location": "current",
            "count": 2,
            "timestamp": datetime.now().isoformat(),
            "note": "Mock data - API key not configured"
        }
    
    async def get_health_news(self, location: str = "current") -> Dict[str, Any]:
        """Get health and medical news"""
        if not self.api_key:
            return {"error": "API key not configured"}
        
        try:
            url = f"{self.base_url}/everything"
            params = {
                "q": f"health medical emergency {location}",
                "apiKey": self.api_key,
                "language": "en",
                "sortBy": "publishedAt",
                "pageSize": 10
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params)
                data = response.json()
                
                return {
                    "articles": data.get("articles", []),
                    "location": location,
                    "count": len(data.get("articles", [])),
                    "timestamp": datetime.now().isoformat()
                }
        
        except Exception as e:
            return {"error": f"Health news error: {str(e)}"}

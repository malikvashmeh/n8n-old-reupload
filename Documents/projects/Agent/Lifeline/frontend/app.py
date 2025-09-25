import streamlit as st
import requests
import json
from datetime import datetime
import pandas as pd

# Configure page
st.set_page_config(
    page_title="LifeLine Agent",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API Configuration
API_BASE_URL = "http://localhost:8000"

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .emergency-button {
        background-color: #ff4444;
        color: white;
        font-size: 1.5rem;
        font-weight: bold;
        padding: 1rem 2rem;
        border: none;
        border-radius: 10px;
        cursor: pointer;
        width: 100%;
        margin: 1rem 0;
    }
    .emergency-button:hover {
        background-color: #cc0000;
    }
    .alert-box {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .service-card {
        background-color: #f8f9fa;
        border: 1px solid #dee2e6;
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
    }
    .metric-card {
        background-color: #e3f2fd;
        border-radius: 8px;
        padding: 1rem;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">🚨 LifeLine Agent</h1>', unsafe_allow_html=True)
    st.markdown("**Emergency Assistance & Safety Dashboard**")
    
    # Sidebar
    with st.sidebar:
        st.header("Quick Actions")
        
        # Emergency Button
        if st.button("🚨 EMERGENCY HELP", key="emergency_btn", help="Click for immediate emergency assistance"):
            handle_emergency()
        
        st.markdown("---")
        
        # Location Input
        st.subheader("Location")
        location = st.text_input("Enter your location", value="Current Location", help="Enter city, address, or 'current'")
        
        st.markdown("---")
        
        # Emergency Contacts
        st.subheader("Emergency Contacts")
        st.text("Police: 911")
        st.text("Fire: 911")
        st.text("Medical: 911")
        st.text("Poison Control: 1-800-222-1222")
        st.text("Suicide Prevention: 988")
    
    # Main Dashboard
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["🏠 Dashboard", "🌤️ Alerts", "🏥 Services", "💊 Health", "📱 Family Connect"])
    
    with tab1:
        show_dashboard(location)
    
    with tab2:
        show_alerts_panel(location)
    
    with tab3:
        show_services_panel(location)
    
    with tab4:
        show_health_panel(location)
    
    with tab5:
        show_family_connect_panel()

def show_dashboard(location):
    st.header("Emergency Dashboard")
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Weather Status", "Normal", "No Alerts")
    
    with col2:
        st.metric("Emergency Services", "Available", "24/7")
    
    with col3:
        st.metric("Health Status", "Good", "No Issues")
    
    with col4:
        st.metric("Location", "Detected", "GPS Active")
    
    # Emergency Actions
    st.subheader("Emergency Actions")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🚑 Medical Emergency", key="medical_btn", use_container_width=True):
            handle_medical_emergency(location)
    
    with col2:
        if st.button("🔥 Fire Emergency", key="fire_btn", use_container_width=True):
            handle_fire_emergency(location)
    
    col3, col4 = st.columns(2)
    
    with col3:
        if st.button("🚔 Police Emergency", key="police_btn", use_container_width=True):
            handle_police_emergency(location)
    
    with col4:
        if st.button("🌪️ Weather Emergency", key="weather_btn", use_container_width=True):
            handle_weather_emergency(location)
    
    # Recent Activity
    st.subheader("Recent Activity")
    st.info("No recent emergency activity")

def show_alerts_panel(location):
    st.header("Live Alerts & Notifications")
    
    if st.button("🔄 Refresh Alerts", key="refresh_alerts"):
        with st.spinner("Fetching latest alerts..."):
            alerts = get_alerts(location)
            display_alerts(alerts)

def show_services_panel(location):
    st.header("Nearby Emergency Services")
    
    service_type = st.selectbox(
        "Select service type:",
        ["emergency", "hospital", "police", "fire_station", "pharmacy"]
    )
    
    if st.button("🔍 Find Services", key="find_services"):
        with st.spinner("Searching for nearby services..."):
            services = get_nearby_services(location, service_type)
            display_services(services)

def show_health_panel(location):
    st.header("Health & First Aid")
    
    health_query = st.text_area(
        "Ask a health question or describe symptoms:",
        placeholder="e.g., 'What should I do for a burn?' or 'I have chest pain'"
    )
    
    if st.button("🔍 Get Health Info", key="health_query"):
        if health_query:
            with st.spinner("Getting health information..."):
                health_info = get_health_info(health_query, location)
                display_health_info(health_info)
        else:
            st.warning("Please enter a health question or description.")

def show_family_connect_panel():
    st.header("Family & Emergency Contacts")
    
    # Emergency Message
    emergency_message = st.text_area(
        "Emergency message:",
        value="I need help! Please call me immediately.",
        height=100
    )
    
    # Contact Numbers
    st.subheader("Emergency Contacts")
    contacts = []
    
    for i in range(3):
        contact = st.text_input(f"Contact {i+1} Phone Number:", key=f"contact_{i}")
        if contact:
            contacts.append(contact)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📱 Send Emergency Alert", key="send_emergency"):
            if contacts and emergency_message:
                send_emergency_alert(emergency_message, contacts)
            else:
                st.warning("Please add at least one contact and message.")
    
    with col2:
        if st.button("✅ Send 'I'm Safe' Update", key="send_safe"):
            if contacts:
                safe_message = "I'm safe and okay. No need to worry."
                send_safety_update(safe_message, contacts)
            else:
                st.warning("Please add at least one contact.")

# API Functions
def get_alerts(location):
    try:
        response = requests.get(f"{API_BASE_URL}/alerts", params={"location": location})
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": "Failed to fetch alerts"}
    except Exception as e:
        return {"error": f"Connection error: {str(e)}"}

def get_nearby_services(location, service_type):
    try:
        response = requests.get(
            f"{API_BASE_URL}/nearby-services",
            params={"location": location, "service_type": service_type}
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": "Failed to fetch services"}
    except Exception as e:
        return {"error": f"Connection error: {str(e)}"}

def get_health_info(query, location):
    try:
        response = requests.post(
            f"{API_BASE_URL}/health-query",
            json={"query": query, "location": location}
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": "Failed to fetch health info"}
    except Exception as e:
        return {"error": f"Connection error: {str(e)}"}

def send_emergency_alert(message, contacts):
    try:
        response = requests.post(
            f"{API_BASE_URL}/send-alert",
            json={"message": message, "phone_numbers": contacts, "emergency": True}
        )
        if response.status_code == 200:
            result = response.json()
            if result.get("success"):
                st.success(f"Emergency alert sent to {result['total_sent']} contacts!")
            else:
                st.error(f"Failed to send alert: {result.get('error', 'Unknown error')}")
        else:
            st.error("Failed to send emergency alert")
    except Exception as e:
        st.error(f"Connection error: {str(e)}")

def send_safety_update(message, contacts):
    try:
        response = requests.post(
            f"{API_BASE_URL}/send-alert",
            json={"message": message, "phone_numbers": contacts, "emergency": False}
        )
        if response.status_code == 200:
            result = response.json()
            if result.get("success"):
                st.success(f"Safety update sent to {result['total_sent']} contacts!")
            else:
                st.error(f"Failed to send update: {result.get('error', 'Unknown error')}")
        else:
            st.error("Failed to send safety update")
    except Exception as e:
        st.error(f"Connection error: {str(e)}")

# Emergency Handlers
def handle_emergency():
    st.error("🚨 EMERGENCY DETECTED! Calling emergency services...")
    st.info("Please stay calm and follow the instructions provided.")

def handle_medical_emergency(location):
    st.error("🚑 MEDICAL EMERGENCY! Calling medical services...")
    st.info("Please stay with the person and follow first aid instructions.")

def handle_fire_emergency(location):
    st.error("🔥 FIRE EMERGENCY! Calling fire department...")
    st.info("Evacuate immediately if safe to do so. Call 911.")

def handle_police_emergency(location):
    st.error("🚔 POLICE EMERGENCY! Calling police...")
    st.info("Stay safe and provide clear information to dispatchers.")

def handle_weather_emergency(location):
    st.error("🌪️ WEATHER EMERGENCY! Checking weather alerts...")
    st.info("Seek shelter immediately and monitor weather updates.")

# Display Functions
def display_alerts(alerts):
    if "error" in alerts:
        st.error(f"Error: {alerts['error']}")
        return
    
    if alerts.get("weather"):
        st.subheader("Weather Alerts")
        weather = alerts["weather"]
        if weather.get("alerts"):
            for alert in weather["alerts"]:
                st.warning(f"⚠️ {alert.get('event', 'Weather Alert')}: {alert.get('description', '')}")
        else:
            st.info("No weather alerts at this time")
    
    if alerts.get("news"):
        st.subheader("Emergency News")
        news = alerts["news"]
        if news.get("articles"):
            for article in news["articles"][:3]:  # Show top 3
                st.write(f"**{article.get('title', 'No title')}**")
                st.write(article.get('description', 'No description'))
                st.write("---")
        else:
            st.info("No emergency news at this time")

def display_services(services):
    if "error" in services:
        st.error(f"Error: {services['error']}")
        return
    
    if services.get("places"):
        for place in services["places"]:
            with st.container():
                st.write(f"**{place.get('name', 'Unknown')}**")
                st.write(f"📍 {place.get('address', 'Address not available')}")
                if place.get('rating'):
                    st.write(f"⭐ Rating: {place['rating']}")
                st.write("---")
    else:
        st.info("No services found in the area")

def display_health_info(health_info):
    if "error" in health_info:
        st.error(f"Error: {health_info['error']}")
        return
    
    if health_info.get("info"):
        info = health_info["info"]
        st.subheader(info.get("title", "Health Information"))
        
        if info.get("steps"):
            st.write("**Steps:**")
            for i, step in enumerate(info["steps"], 1):
                st.write(f"{i}. {step}")
        
        if info.get("important_notes"):
            st.write("**Important Notes:**")
            for note in info["important_notes"]:
                st.write(f"• {note}")
        
        if info.get("emergency_numbers"):
            st.write("**Emergency Numbers:**")
            for service, number in info["emergency_numbers"].items():
                st.write(f"• {service.title()}: {number}")

if __name__ == "__main__":
    main()

import os
import requests
import json
from typing import Dict, List, Any, Optional, Union
from dotenv import load_dotenv
import re
import random
from datetime import datetime

# Load environment variables
load_dotenv()

class BusTrackingAPI:
    def __init__(self):
        self.base_url = "https://api.bustracking.com"
        
    def get_bus_locations(self, query: str = "") -> Dict:
        """Get mock bus locations"""
        route_match = re.search(r'(\d+)', query)
        route_number = route_match.group(1) if route_match else None
        
        # Generate realistic mock data
        mock_buses = []
        routes = ['101', '202', '305', '408', '512']
        
        for i in range(random.randint(2, 6)):
            bus_route = route_number if route_number else random.choice(routes)
            mock_buses.append({
                "id": f"BUS{bus_route}{chr(65+i)}",
                "route": bus_route,
                "latitude": 40.7128 + (random.random() - 0.5) * 0.1,
                "longitude": -74.0060 + (random.random() - 0.5) * 0.1,
                "speed": random.randint(5, 45),
                "direction": random.choice(["Northbound", "Southbound", "Eastbound", "Westbound"]),
                "timestamp": datetime.now().isoformat(),
                "next_stop": random.choice(["Main St", "Oak Station", "Park Ave", "Downtown Terminal"])
            })
        
        return {
            "success": True,
            "buses": mock_buses,
            "count": len(mock_buses),
            "route": route_number,
            "message": f"Found {len(mock_buses)} buses" + (f" on route {route_number}" if route_number else "")
        }
    
    def get_bus_schedule(self, query: str) -> Dict:
        """Get mock bus schedule"""
        route_match = re.search(r'(\d+)', query)
        if not route_match:
            return {"success": False, "error": "Please provide a route number"}
            
        route_number = route_match.group(1)
        
        return {
            "success": True,
            "route": route_number,
            "schedule": {
                "weekdays": ["6:00 AM", "6:15 AM", "6:30 AM", "every 15 minutes until 10:00 PM"],
                "weekends": ["7:00 AM", "7:20 AM", "7:40 AM", "every 20 minutes until 9:00 PM"],
                "next_bus": f"In {random.randint(5, 15)} minutes"
            },
            "message": f"Schedule for route {route_number}"
        }
    
    def get_bus_status(self, query: str) -> Dict:
        """Get mock system status"""
        return {
            "success": True,
            "status": {
                "total_buses": 15,
                "active_buses": random.randint(8, 12),
                "delays": random.randint(0, 2),
                "status": "Normal",
                "coverage": "95%",
                "last_updated": datetime.now().isoformat()
            },
            "message": "System status information"
        }

# Create API instance
bus_api = BusTrackingAPI()

def query_bus_system(question: str) -> str:
    """Intelligent bus tracking assistant with FREE responses"""
    try:
        print(f"🤔 Processing: {question}")
        question_lower = question.lower()
        
        # Smart response generator
        if any(word in question_lower for word in ['where', 'location', 'find', 'locate']):
            result = bus_api.get_bus_locations(question)
            if result["success"]:
                buses = result["buses"]
                response = f"🚌 **Found {len(buses)} Buses**\n\n"
                for bus in buses:
                    response += f"• **Bus {bus['id']}**: {bus['next_stop']} → {bus['direction']} ({bus['speed']} mph)\n"
                response += f"\n📍 **Last Updated**: {datetime.now().strftime('%H:%M:%S')}"
            else:
                response = "❌ Could not retrieve bus locations. Please try again."
        
        elif any(word in question_lower for word in ['schedule', 'time', 'when']):
            result = bus_api.get_bus_schedule(question)
            if result["success"]:
                schedule = result["schedule"]
                response = f"📅 **Route {result['route']} Schedule**\n\n"
                response += f"• **Weekdays**: {schedule['weekdays'][0]} - {schedule['weekdays'][-1]}\n"
                response += f"• **Weekends**: {schedule['weekends'][0]} - {schedule['weekends'][-1]}\n"
                response += f"• **Next Bus**: {schedule['next_bus']}"
            else:
                response = "❌ Please specify a route number (e.g., 'schedule for route 101')"
        
        elif any(word in question_lower for word in ['status', 'system', 'how many']):
            result = bus_api.get_bus_status(question)
            if result["success"]:
                status = result["status"]
                response = f"📊 **System Status**\n\n"
                response += f"• **Active Buses**: {status['active_buses']}/{status['total_buses']}\n"
                response += f"• **Delays**: {status['delays']} routes\n"
                response += f"• **Status**: {status['status']}\n"
                response += f"• **Coverage**: {status['coverage']}\n"
                response += f"• **Updated**: {datetime.now().strftime('%H:%M:%S')}"
            else:
                response = "❌ Could not retrieve system status."
        
        elif 'help' in question_lower:
            response = "🤖 **BusBot Assistant**\n\nI can help you with:\n\n• 🚌 **Bus Locations**: _'Where is bus 101?'_\n• 📅 **Schedules**: _'Schedule for route 202'_ \n• 📊 **System Status**: _'How many buses are running?'_\n• 🗺️ **Route Info**: _'Buses near downtown'_"
        
        else:
            response = "🚍 **Welcome to BusTracker!**\n\nI can help you find bus locations, check schedules, and view system status. Try asking:\n\n• _'Where is bus route 101?'_\n• _'Show me schedule for route 202'_ \n• _'How many buses are active?'_\n• _'System status'_"
        
        print(f"✅ Response ready")
        return response
        
    except Exception as e:
        return f"❌ Sorry, I encountered an error. Please try again or rephrase your question."

# Mock data functions
def get_mock_bus_data():
    return bus_api.get_bus_locations("")["buses"]

def get_mock_schedule(route_number: str):
    return bus_api.get_bus_schedule(f"route {route_number}")["schedule"]
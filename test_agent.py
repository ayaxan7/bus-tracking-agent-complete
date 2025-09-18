from agent import query_bus_system
from dotenv import load_dotenv
import os
import time

# Load environment variables
load_dotenv()

def test_bus_agent():
    """Test the bus tracking agent with various scenarios"""
    
    print("🚌 Testing Bus Tracking Agent")
    print("=" * 50)
    
    test_cases = [
        # Location queries
        "Where is bus route 101?",
        "Show me all active buses",
        "Find buses on route 202",
        
        # Schedule queries  
        "What's the schedule for route 305?",
        "When does route 101 run?",
        
        # System status
        "What's the system status?",
        "How many buses are running?",
        
        # Edge cases
        "Where is bus route 999?",
        "Tell me about pizza delivery",  # Should handle gracefully
    ]
    
    for i, query in enumerate(test_cases, 1):
        print(f"\nTest {i}: {query}")
        print("-" * 40)
        
        try:
            response = query_bus_system(query)
            print(f"✅ Response: {response}")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("-" * 40)
        time.sleep(1)  # Avoid rate limiting
    
    print("\n" + "=" * 50)
    print("Testing completed! 🎉")

if __name__ == "__main__":
    # Check API configuration
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ OPENAI_API_KEY not found in .env file")
        print("💡 Get one from: https://platform.openai.com/api-keys")
    else:
        print("✅ OpenAI API key found")
    
    if not os.getenv("BUS_TRACKING_API_KEY"):
        print("⚠️  BUS_TRACKING_API_KEY not found - using demo mode")
    else:
        print("✅ Bus tracking API key found")
    
    # Run tests
    test_bus_agent()
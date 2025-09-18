from agent import query_bus_system

def test_free_agent():
    print("🚌 Testing FREE Bus Agent")
    print("=" * 50)
    
    test_questions = [
        "Where is bus route 101?",
        "Show me all buses",
        "What's the schedule for route 202?",
        "System status",
        "How many buses are running?",
        "Help"
    ]
    
    for question in test_questions:
        print(f"\n❓ Question: {question}")
        print("-" * 40)
        response = query_bus_system(question)
        print(f"💬 Response: {response}")
        print("-" * 40)

if __name__ == "__main__":
    test_free_agent()
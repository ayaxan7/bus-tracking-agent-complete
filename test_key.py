import os
from dotenv import load_dotenv
import openai  # Use the older import style

print("🔍 Testing OpenAI API key...")

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv('OPENAI_API_KEY')
print(f"API key found: {bool(api_key)}")

if api_key:
    try:
        # Set the API key (older method)
        openai.api_key = api_key
        
        # Make a test API call using older syntax
        response = openai.ChatCompletion.create(
            model='gpt-3.5-turbo',
            messages=[{'role': 'user', 'content': 'Hello'}],
            max_tokens=5
        )
        
        print('✅ API key works!')
        print(f"Response: {response['choices'][0]['message']['content']}")
        
    except Exception as e:
        print(f'❌ Error: {e}')
        print(f'Error type: {type(e).__name__}')
else:
    print("❌ No API key found in .env file")
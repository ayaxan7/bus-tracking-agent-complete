import streamlit as st
import json
from agent import query_bus_system, get_mock_bus_data, get_mock_schedule
from dotenv import load_dotenv
import os
import time
import random
from datetime import datetime
import pyttsx3

# Load environment variables
load_dotenv()

# Initialize TTS engine
def init_tts():
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 180)  # speech speed
        engine.setProperty('volume', 0.9)  # volume
        return engine
    except:
        return None

def speak(text):
    try:
        safe_text = json.dumps(text)  # safely escape quotes/backslashes
        js_code = f"<script>speakText({safe_text});</script>"
        st.components.v1.html(js_code, height=0)
        if st.session_state.tts_engine:
            st.session_state.tts_engine.say(text)
            st.session_state.tts_engine.runAndWait()
    except Exception as e:
        print(f"TTS Error: {e}")

# Page configuration
st.set_page_config(
    page_title="🚌 Bus Tracking AI Agent",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS and JS
st.markdown("""
<style>
/* ... Your full CSS from the previous code ... */
</style>

<script>
function speakText(text) {
    if ('speechSynthesis' in window) {
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.rate = 1.0;
        utterance.pitch = 1.0;
        utterance.volume = 0.8;
        speechSynthesis.speak(utterance);
    }
}
</script>
""", unsafe_allow_html=True)

# ---------------- Session State ----------------
def initialize_session_state():
    if 'user_query' not in st.session_state: st.session_state.user_query = ""
    if 'last_response' not in st.session_state: st.session_state.last_response = ""
    if 'query_history' not in st.session_state: st.session_state.query_history = []
    if 'api_connected' not in st.session_state: st.session_state.api_connected = bool(os.getenv("BUS_TRACKING_API_KEY"))
    if 'notifications' not in st.session_state: st.session_state.notifications = []
    if 'last_notification_check' not in st.session_state: st.session_state.last_notification_check = time.time()
    if 'tts_engine' not in st.session_state: st.session_state.tts_engine = init_tts()

# ---------------- Notifications ----------------
def add_notification(title, message, type="info", duration=5000):
    notification = {
        "id": len(st.session_state.notifications),
        "title": title,
        "message": message,
        "type": type,
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "duration": duration
    }
    st.session_state.notifications.append(notification)
    # Browser notification
    browser_script = f"""
    <script>
    if("Notification" in window && Notification.permission === "granted") {{
        new Notification("{title}", {{ body: "{message}" }});
    }}
    </script>
    """
    st.components.v1.html(browser_script, height=0)

def display_notifications():
    if st.session_state.notifications:
        notifications_html = "<div class='notification-container'>"
        for n in st.session_state.notifications[-5:]:
            notifications_html += f"""
            <div class="notification {n['type']}">
                <div class="notification-header">
                    <span class="notification-title">{n['title']}</span>
                    <div>
                        <span class="notification-time">{n['timestamp']}</span>
                    </div>
                </div>
                <div class="notification-content">{n['message']}</div>
            </div>
            """
        notifications_html += "</div>"
        st.components.v1.html(notifications_html, height=400)

# ---------------- Sidebar ----------------
def display_sidebar():
    with st.sidebar:
        st.header("🚌 Quick Actions")
        if st.button("📍 Get All Bus Locations"):
            st.session_state.user_query = "Show me all active buses"
            add_notification("📍 Bus Locations", "Fetching all active bus locations...", "info")
        if st.button("🕒 System Status"):
            st.session_state.user_query = "What's the current system status?"
            add_notification("📊 System Status", "Checking system status...", "info")

# ---------------- Main ----------------
def display_response():
    response = st.session_state.last_response
    if "error" in response.lower(): box_class = "error-box"
    elif "found" in response.lower() or "schedule" in response.lower(): box_class = "success-box"
    else: box_class = "response-box"
    st.markdown(f"""
    <div class="{box_class}">
        <h3>💡 Response</h3>
        <p>{response}</p>
    </div>
    """, unsafe_allow_html=True)
    speak(response)

def process_query(query: str):
    with st.spinner("🔍 BusBot is thinking..."):
        time.sleep(1)
        response = query_bus_system(query)
        timestamp = time.strftime("%H:%M:%S")
        st.session_state.query_history.append((query, response, timestamp))
        st.session_state.last_response = response
        add_notification("✅ Response Ready", "Your query has been processed successfully!", "success")
        st.rerun()

def main():
    initialize_session_state()
    display_notifications()
    col1, col2 = st.columns([3,1])
    with col1:
        st.markdown('<h1 class="main-header">🚌 Bus Tracking AI Agent</h1>', unsafe_allow_html=True)
        st.markdown('<p class="sub-header">Ask me anything about bus locations, schedules, and system status</p>', unsafe_allow_html=True)
        user_query = st.text_input("💬 Ask your question:", value=st.session_state.user_query, placeholder="e.g., Where is bus route 101?")
        if st.button("🚀 Ask BusBot"):
            if user_query.strip(): process_query(user_query)
            else: add_notification("❌ Error", "Please enter a question about bus tracking", "danger")
        if st.session_state.last_response:
            display_response()
        if st.session_state.query_history:
            with st.expander("📜 Query History", expanded=False):
                for i, (q, r, t) in enumerate(reversed(st.session_state.query_history[-5:])):
                    st.write(f"**{t}**: {q}")
    with col2:
        display_sidebar()

if __name__ == "__main__":
    main()
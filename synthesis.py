from google import genai
from config import GEMINI_API_KEY
import json

def get_gemini_client():
    if not GEMINI_API_KEY:
        print("Warning: GEMINI_API_KEY not set. Cannot synthesize data.")
        return None
    return genai.Client(api_key=GEMINI_API_KEY)

def generate_traffic_report(events_data, traffic_baselines):
    """
    Uses Gemini to synthesize a short-term traffic report based on today/tomorrow's events
    and the current traffic baselines.
    """
    client = get_gemini_client()
    if not client:
        return "Traffic report unavailable (Missing API Key)."

    # Filter events for roughly the next 48 hours for the context
    # Since we don't have complex date parsing here, we'll just pass the first 5 events
    # assuming they are the soonest.
    soon_events = events_data[:5] if events_data else []
    
    prompt = f"""
You are an AI traffic assistant for the Atlanta Gulch condo community elevator e-ink display.
Based on the following data, write a concise, friendly summary of what traffic will be like 
hour-by-hour today and tomorrow. 

Explicitly mention how the local events will impact specific times or areas.
Keep the formatting high-contrast and simple for an e-ink display (use short bullet points or short paragraphs).
Do not use emojis as they may not render well on e-ink.

Upcoming Events (Today/Tomorrow focus):
{json.dumps(soon_events, indent=2)}

Current Traffic Egress Baselines:
{json.dumps(traffic_baselines, indent=2)}
"""

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        return response.text
    except Exception as e:
        print(f"Error generating traffic report: {e}")
        return "Error generating traffic report."

def generate_community_calendar(events_data):
    """
    Uses Gemini to format the raw 3-week event data into a clean, readable calendar format.
    """
    client = get_gemini_client()
    if not client:
        return "Community calendar unavailable (Missing API Key)."

    prompt = f"""
You are an AI assistant formatting data for an elevator e-ink display in the Atlanta Gulch.
Format the following list of events over the next 3 weeks into a clean, easy-to-read chronological list.
Group them by Date (e.g., "This Week", "Next Week" or specific days).
Highlight major events (like big concerts or sports games).
Do not use emojis. Keep it concise so residents can read it during a short elevator ride.

Raw Event Data:
{json.dumps(events_data, indent=2)}
"""

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        return response.text
    except Exception as e:
        print(f"Error generating community calendar: {e}")
        return "Error generating community calendar."

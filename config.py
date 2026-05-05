import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv(override=True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")
TICKETMASTER_API_KEY = os.getenv("TICKETMASTER_API_KEY")

# Center point of the Atlanta Gulch (approximate near State Farm Arena)
GULCH_LAT = "33.7573"
GULCH_LON = "-84.3963"
GULCH_RADIUS_MILES = "2"

def validate_keys():
    missing_keys = []
    if not GEMINI_API_KEY:
        missing_keys.append("GEMINI_API_KEY")
    if not GOOGLE_MAPS_API_KEY:
        missing_keys.append("GOOGLE_MAPS_API_KEY")
    if not TICKETMASTER_API_KEY:
        missing_keys.append("TICKETMASTER_API_KEY")
        
    if missing_keys:
        raise ValueError(f"Missing required API keys in .env file: {', '.join(missing_keys)}")

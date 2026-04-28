import requests
from datetime import datetime, timedelta
from config import TICKETMASTER_API_KEY, GULCH_LAT, GULCH_LON

def get_upcoming_events(days=21):
    """
    Fetches upcoming events in the Atlanta Gulch area from Ticketmaster.
    Returns a list of parsed events for the next `days` days.
    """
    if not TICKETMASTER_API_KEY:
        print("Warning: TICKETMASTER_API_KEY not set. Cannot fetch events.")
        return []

    # Ticketmaster API endpoint for event search
    url = "https://app.ticketmaster.com/discovery/v2/events.json"
    
    # Calculate date range
    start_date = datetime.utcnow()
    end_date = start_date + timedelta(days=days)
    
    # Format dates as ISO 8601 strings (e.g., 2023-10-25T14:30:00Z)
    start_str = start_date.strftime("%Y-%m-%dT%H:%M:%SZ")
    end_str = end_date.strftime("%Y-%m-%dT%H:%M:%SZ")

    # Parameters to query around Atlanta Gulch
    # Ticketmaster supports latlong parameter in format "lat,long"
    latlong = f"{GULCH_LAT},{GULCH_LON}"
    
    params = {
        "apikey": TICKETMASTER_API_KEY,
        "latlong": latlong,
        "radius": "2", # 2 miles radius
        "unit": "miles",
        "startDateTime": start_str,
        "endDateTime": end_str,
        "sort": "date,asc",
        "size": 50 # Fetch up to 50 events
    }
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        events = []
        if "_embedded" in data and "events" in data["_embedded"]:
            for item in data["_embedded"]["events"]:
                # Extract relevant info
                event_name = item.get("name", "Unknown Event")
                
                # Dates
                dates = item.get("dates", {}).get("start", {})
                local_date = dates.get("localDate", "")
                local_time = dates.get("localTime", "")
                date_str = f"{local_date} {local_time}".strip()
                
                # Venues
                venue_name = "Unknown Venue"
                if "_embedded" in item and "venues" in item["_embedded"]:
                    venues = item["_embedded"]["venues"]
                    if venues:
                        venue_name = venues[0].get("name", "Unknown Venue")
                
                events.append({
                    "name": event_name,
                    "date": date_str,
                    "venue": venue_name
                })
                
        return events
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching from Ticketmaster: {e}")
        return []

if __name__ == "__main__":
    # Test execution
    events = get_upcoming_events()
    for e in events:
        print(f"{e['date']} - {e['name']} @ {e['venue']}")

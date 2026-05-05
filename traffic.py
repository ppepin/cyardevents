import requests
from config import GOOGLE_MAPS_API_KEY

def get_route_traffic(origin, destination):
    """
    Fetches the duration and duration_in_traffic from origin to destination 
    using the Google Maps Routes API (Directions API can also be used).
    We use the Directions API here for simplicity.
    """
    if not GOOGLE_MAPS_API_KEY:
        print("Warning: GOOGLE_MAPS_API_KEY not set. Cannot fetch traffic.")
        return None

    url = "https://maps.googleapis.com/maps/api/directions/json"
    
    params = {
        "origin": origin,
        "destination": destination,
        "departure_time": "now", # Requires departure_time for traffic
        "key": GOOGLE_MAPS_API_KEY
    }
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        if data.get("status") == "OK" and data.get("routes"):
            route = data["routes"][0]
            leg = route["legs"][0]
            
            summary = route.get("summary", "Unknown Route")
            duration = leg.get("duration", {}).get("text", "Unknown")
            duration_in_traffic = leg.get("duration_in_traffic", {}).get("text", "Unknown")
            
            return {
                "route_summary": summary,
                "origin": leg.get("start_address"),
                "destination": leg.get("end_address"),
                "duration_typical": duration,
                "duration_current": duration_in_traffic
            }
        else:
            print(f"Maps API returned status: {data.get('status')}")
            if "error_message" in data:
                print(f"Error message: {data['error_message']}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"Error fetching from Google Maps: {e}")
        return None

def get_gulch_traffic_baselines():
    """
    Fetches traffic data for key egress routes from the Atlanta Gulch.
    """
    origin = "State Farm Arena, 1 State Farm Dr, Atlanta, GA 30303"
    
    # Define a few key destinations representing major highways
    destinations = {
        "I-75/85 North": "I-75 N & I-85 N, Atlanta, GA",
        "I-75/85 South": "I-75 S & I-85 S, Atlanta, GA",
        "I-20 East": "I-20 E, Atlanta, GA",
        "I-20 West": "I-20 W, Atlanta, GA"
    }
    
    baselines = {}
    for name, dest in destinations.items():
        print(f"Fetching traffic for {name}...")
        traffic = get_route_traffic(origin, dest)
        if traffic:
            baselines[name] = traffic
            
    return baselines

if __name__ == "__main__":
    baselines = get_gulch_traffic_baselines()
    print(baselines)

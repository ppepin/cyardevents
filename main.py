import json
import sys
from events import get_upcoming_events
from traffic import get_gulch_traffic_baselines
from synthesis import generate_traffic_report, generate_community_calendar
import datetime

def generate_mock_data():
    return {
        "last_updated": datetime.datetime.now().isoformat(),
        "panels": {
            "traffic_report": "Traffic Report (MOCK DATA):\n\n* TODAY: Expect heavier than usual traffic on I-75/85 South around 6:00 PM due to the Hawks game at State Farm Arena. Consider leaving before 5:00 PM.\n* TOMORROW: Regular commuter traffic in the morning. A large convention starting at 10 AM at the GWCC will cause localized congestion on Northside Drive.",
            "community_calendar": "Upcoming Events (MOCK DATA):\n\nThis Week:\n- Hawks vs. Bulls @ State Farm Arena (Tonight, 7:30 PM)\n- Tech Expo 2026 @ GWCC (Tomorrow, 10:00 AM)\n\nNext Week:\n- Taylor Swift Concert @ Mercedes-Benz Stadium (Friday, 7:00 PM)\n- Centennial Park Food Festival (Saturday, 12:00 PM)"
        },
        "raw_data": {
            "events_count": 4,
            "traffic_routes_checked": 4,
            "is_mock": True
        }
    }

def main():
    print("Starting Elevator E-Ink Traffic & Events Service Pipeline...")
    
    use_mock = "--mock" in sys.argv
    
    if use_mock:
        print("MOCK MODE ENABLED: Bypassing API calls to generate sample data...")
        output = generate_mock_data()
    else:
        # 1. Fetch Events (3-week horizon)
        print("Fetching upcoming events...")
        events = get_upcoming_events(days=21)
        print(f"Found {len(events)} events.")

        # 2. Fetch Traffic Baselines
        print("Fetching current traffic baselines...")
        traffic = get_gulch_traffic_baselines()
        
        # 3. Synthesize Data with AI
        print("Synthesizing Traffic Report...")
        traffic_report = generate_traffic_report(events, traffic)
        
        print("Synthesizing Community Calendar...")
        community_calendar = generate_community_calendar(events)
        
        # 4. Generate Output Payload
        output = {
            "last_updated": datetime.datetime.now().isoformat(),
            "panels": {
                "traffic_report": traffic_report,
                "community_calendar": community_calendar
            },
            "raw_data": {
                "events_count": len(events),
                "traffic_routes_checked": len(traffic) if traffic else 0,
                "is_mock": False
            }
        }
    
    # 5. Save to File
    output_file = "eink_display_data.json"
    with open(output_file, "w") as f:
        json.dump(output, f, indent=4)
        
    print(f"Pipeline complete. Data saved to {output_file}.")

if __name__ == "__main__":
    main()


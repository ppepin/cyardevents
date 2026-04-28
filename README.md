# Elevator E-Ink Traffic & Events Service

This service replicates the "Ask Maps" capability for a local condo community elevator display. It gathers local events, checks real-time traffic egress routes, and uses the Gemini API to synthesize high-contrast, easy-to-read text for an e-ink display.

## Architecture

1. **Events Module (`events.py`)**: Fetches a 3-week calendar of events around the Atlanta Gulch using the Ticketmaster Discovery API.
2. **Traffic Module (`traffic.py`)**: Checks real-time travel durations for major egress routes (I-75/85, I-20) using the Google Maps Directions API.
3. **Synthesis Module (`synthesis.py`)**: Passes the raw data into Gemini to generate two text panels:
   - A short-term traffic report predicting impact based on immediate events.
   - A clean 3-week community event calendar.
4. **Main (`main.py`)**: Orchestrates the modules and outputs to `eink_display_data.json`.

## Setup Instructions

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure Environment Variables:
   - Copy `.env.example` to `.env`: `cp .env.example .env`
   - Fill in your API keys in the `.env` file:
     - `GEMINI_API_KEY`: Get from Google AI Studio.
     - `GOOGLE_MAPS_API_KEY`: Get from Google Cloud Console (Enable Directions API).
     - `TICKETMASTER_API_KEY`: Get from Ticketmaster Developer Portal.

3. Run the Service:
   ```bash
   python main.py
   ```
   *Note: If you are waiting on API billing approval, you can run the script in mock mode to generate sample data for testing your display integration:*
   ```bash
   python main.py --mock
   ```

4. E-Ink Display Integration:
   - The script produces an `eink_display_data.json` file.
   - Configure your e-ink display (e.g., via a Raspberry Pi) to read this JSON file and render the `traffic_report` and `community_calendar` fields.
   - Run `main.py` via a cron job (e.g., every hour) to keep the display updated.

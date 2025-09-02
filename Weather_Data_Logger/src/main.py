import json
from datetime import datetime
from pathlib import Path

from api_handler import WeatherAPIClient
from data_logger import append_row_csv

# File paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = PROJECT_ROOT / "config" / "config.json"
CSV_PATH = PROJECT_ROOT / "data" / "weather_log.csv"

HEADER = ["timestamp", "city", "temp", "humidity", "pressure", "wind_speed", "weather"]

def load_config():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def main():
    cfg = load_config()
    client = WeatherAPIClient(cfg["api_key"], cfg["base_url"])

    # Fetch weather by lat/lon
    weather_data = client.get_current_weather(
        lat=cfg["lat"],
        lon=cfg["lon"],
        units=cfg["units"]
    )

    # Add timestamp
    row = {"timestamp": datetime.now().isoformat(), **weather_data}

    # Save to CSV
    append_row_csv(str(CSV_PATH), row, HEADER)

    print("Weather logged:", row)

if __name__ == "__main__":
    main()

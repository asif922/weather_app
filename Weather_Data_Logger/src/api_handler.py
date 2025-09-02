import requests

class WeatherAPIClient:
    def __init__(self, api_key: str, base_url: str = "https://api.openweathermap.org/data/2.5"):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")

    def get_current_weather(self, lat: float, lon: float, units: str = "metric"):
        """Fetch current weather using latitude and longitude."""
        params = {
            "appid": self.api_key,
            "lat": lat,
            "lon": lon,
            "units": units
        }
        url = f"{self.base_url}/weather"
        response = requests.get(url, params=params)
        response.raise_for_status()   # raise error if request failed
        data = response.json()

        # Extract only useful fields
        return {
            "city": data.get("name"),
            "temp": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "wind_speed": data["wind"]["speed"],
            "weather": data["weather"][0]["description"]
        }

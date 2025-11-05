import requests
from config import WEATHER_API_KEY, CITY, COUNTRY

def get_weather():
    if not WEATHER_API_KEY:
        return {"temp": "--", "desc": "No API key"}
    
    url = f"http://api.weatherapi.com/v1/current.json?key={WEATHER_API_KEY}&q={CITY},{COUNTRY}&aqi=no"
    try:
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        j = r.json()
        return {
            "temp": j["current"]["temp_c"],
            "desc": j["current"]["condition"]["text"],
            "feels": j["current"]["feelslike_c"],
            "humidity": j["current"]["humidity"]
        }
    except Exception as e:
        return {"temp": "--", "desc": "Error"}

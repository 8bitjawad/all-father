import requests
from config import AQICN_TOKEN, CITY

def aqi_category(aqi):
    if aqi is None: return "—"
    if aqi <= 50:   return "Good"
    if aqi <= 100:  return "Moderate"
    if aqi <= 150:  return "Unhealthy (SG)"
    if aqi <= 200:  return "Unhealthy"
    if aqi <= 300:  return "Very Unhealthy"
    return "Hazardous"

def get_aqi():
    if not AQICN_TOKEN:
        return {"aqi": "--", "cat": "No key"}
    url = f"https://api.waqi.info/feed/{CITY}/?token={AQICN_TOKEN}"
    try:
        r = requests.get(url, timeout=5)
        j = r.json()
        if j.get("status") != "ok":
            return {"aqi": "--", "cat": "N/A"}
        aqi = int(j["data"]["aqi"])
        return {"aqi": aqi, "cat": aqi_category(aqi)}
    except Exception:
        return {"aqi": "--", "cat": "Error"}

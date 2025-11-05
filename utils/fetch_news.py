import requests
from config import NEWS_API_KEY, COUNTRY

def get_news():
    if not NEWS_API_KEY:
        return ["(No News API key)"]

    url = "http://api.mediastack.com/v1/news"
    params = {
        "access_key": NEWS_API_KEY,
        "countries": COUNTRY.lower(),
        "languages": "en",
        "limit": 5,
        "sort": "published_desc"
    }

    try:
        r = requests.get(url, params=params, timeout=8)
        r.raise_for_status()
        j = r.json()

        # Extract article titles from the 'data' array
        data = j.get("data", [])
        headlines = [a.get("title") for a in data if a.get("title")]

        if not headlines:
            return ["No headlines available"]
        return headlines[:5]

    except Exception as e:
        print("❌ News fetch error:", e)
        return ["Error fetching news"]

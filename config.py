# Location & units
CITY = "Bengaluru"
COUNTRY = "IN"     # or use LAT, LON below
LAT = 12.9716
LON = 77.5946
UNITS = "metric"          # "metric" or "imperial"
LANG = "en"

# API keys (fill in)
WEATHER_API_KEY = "512e992e4153423b973163701250511"
AQICN_TOKEN = "8b180d2c9d744bc85cb66e98b4e93b5e4e79d359"       # or leave "" to skip AQI
NEWS_API_KEY = "34a2bc3c89300233c1ab974c821f13aa"      # or leave "" to skip news

# Refresh intervals (seconds)
REFRESH_WEATHER = 600  # 10 min
REFRESH_AQI     = 600  # 10 min
REFRESH_NEWS    = 900  # 15 min
REFRESH_CLOCK   = 1    # 1 sec

# Display
FULLSCREEN = False
WINDOW_SIZE = (1280, 720)  # fallback if not fullscreen
TARGET_FPS = 30

# Theme colors (cyberpunk)
COLOR_BG     = (0, 0, 0)
COLOR_NEON   = (0, 255, 255)    # cyan
COLOR_ACCENT = (255, 0, 255)    # magenta
COLOR_DIM    = (120, 120, 140)

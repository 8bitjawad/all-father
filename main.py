import time, threading
from datetime import datetime
from ui import UI
from utils.fetch_weather import get_weather
from utils.fetch_aqi import get_aqi
from utils.fetch_news import get_news
from tts import speak
from config import REFRESH_WEATHER, REFRESH_AQI, REFRESH_NEWS
from boot_sequence import boot_animation

data = {"weather": {}, "aqi": {}, "news": []}
print("[ All-Father INITIALIZING... ]")
time.sleep(0.8)
print("> Linking Weather API...")
time.sleep(0.5)
print("> Fetching AQI data...")
time.sleep(0.5)
print("> Pulling latest headlines...")
time.sleep(0.5)
print("> All systems online.")
time.sleep(1)

def periodic_fetch():
    last_w = last_a = last_n = 0
    while True:
        now = time.time()
        if now - last_w > REFRESH_WEATHER:
            data["weather"] = get_weather()
            last_w = now
        if now - last_a > REFRESH_AQI:
            data["aqi"] = get_aqi()
            last_a = now
        if now - last_n > REFRESH_NEWS:
            data["news"] = get_news()
            last_n = now
        time.sleep(2)

def morning_greeting():
    last_day = None
    while True:
        now = datetime.now()  # Fixed: removed duplicate 'datetime'
        if now.hour == 8 and now.minute == 0 and last_day != now.date():
            w = data.get("weather", {})
            a = data.get("aqi", {})
            msg = f"Good morning. It's {w.get('temp','--')} degrees and {a.get('cat','--')} air quality."
            speak(msg)
            last_day = now.date()
        time.sleep(20)

def main():
    screen = boot_animation()

    hour = datetime.now().hour
    if 5 <= hour < 12:
        speak("Good morning, Jawad.")
    elif 12 <= hour < 18:
        speak("Good afternoon, Jawad.")
    elif 18 <= hour < 22:
        speak("Good evening, Jawad.")
    else:
        speak("Welcome back, Jawad.")
    
    threading.Thread(target=periodic_fetch, daemon=True).start()
    threading.Thread(target=morning_greeting, daemon=True).start()
    
    # Initial data fetch
    data["weather"], data["aqi"], data["news"] = get_weather(), get_aqi(), get_news()
    
    ui = UI()
    running = True
    while running:
        import pygame
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        ui.render(data)
    
    pygame.quit()

if __name__ == "__main__":
    main()
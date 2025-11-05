import pygame
from datetime import datetime

from config import COLOR_BG, COLOR_NEON, COLOR_ACCENT, COLOR_DIM, WINDOW_SIZE, FULLSCREEN, TARGET_FPS
from pathlib import Path

class UI:
    def __init__(self):
        pygame.init()
        flags = pygame.FULLSCREEN if FULLSCREEN else 0
        self.screen = pygame.display.set_mode(WINDOW_SIZE, flags)
        pygame.display.set_caption("All-Father Dashboard")
        self.clock = pygame.time.Clock()
        f = Path("assets/fonts")
        self.font_big = pygame.font.Font(str(f/"Orbitron-Bold.ttf"), 64)
        self.font_med = pygame.font.Font(str(f/"ShareTechMono-Regular.ttf"), 28)
        self.font_small = pygame.font.Font(str(f/"ShareTechMono-Regular.ttf"), 20)
        self.offset = 0

    def draw_text(self, text, font, x, y, color, center=False):
        surf = font.render(text, True, color)
        rect = surf.get_rect(center=(x, y)) if center else (x, y)
        self.screen.blit(surf, rect)

    def render(self, data):
        self.screen.fill(COLOR_BG)
        now = datetime.datetime.now()
        clock_str = now.strftime("%H:%M:%S")
        date_str = now.strftime("%a • %d %b %Y")

        # Header
        self.draw_text("All-Father", self.font_small, 40, 20, COLOR_ACCENT)
        self.draw_text(clock_str, self.font_big, self.screen.get_width()//2, 80, COLOR_NEON, center=True)
        self.draw_text(date_str, self.font_small, self.screen.get_width()//2, 140, COLOR_DIM, center=True)
        # Time-based greeting
        hour = now.hour
        if 5 <= hour < 12:
            greet = "Good Morning, Jawad"
        elif 12 <= hour < 18:
            greet = "Good Afternoon, Jawad"
        elif 18 <= hour < 22:
            greet = "Good Evening, Jawad"
        else:
            greet = "Working late, Jawad?"

        self.draw_text(greet, self.font_small, self.screen.get_width()//2, 170, COLOR_ACCENT, center=True)

        # Weather
        w = data.get("weather", {})
        self.draw_text("WEATHER", self.font_small, 40, 180, COLOR_ACCENT)
        self.draw_text(f"{w.get('temp','--')}°C {w.get('desc','')}", self.font_med, 40, 210, COLOR_NEON)
        self.draw_text(f"Feels: {w.get('feels','--')}°  Humidity: {w.get('humidity','--')}%", self.font_small, 40, 240, COLOR_DIM)

        # AQI
        a = data.get("aqi", {})
        self.draw_text("AIR QUALITY", self.font_small, 40, 280, COLOR_ACCENT)
        self.draw_text(f"AQI: {a.get('aqi','--')} ({a.get('cat','--')})", self.font_med, 40, 310, COLOR_NEON)

        # News marquee
        # === NEWS SECTION ===
        self.draw_text("HEADLINES", self.font_small, 40, 350, COLOR_ACCENT)
        news = data.get("news", [])
        if not news:
            self.draw_text("No news available", self.font_small, 40, 380, COLOR_DIM)
        else:
            y = 380
            for headline in news[:3]:  # show top 3 for readability
                self.draw_text(f"• {headline[:90]}", self.font_small, 40, y, COLOR_NEON)
                y += 25

        pygame.draw.line(self.screen, COLOR_ACCENT, (30, 440), (self.screen.get_width()-30, 440), 1)
        self.draw_text("SYS: OK | MODE: CYBERPUNK | v1.0", self.font_small, self.screen.get_width()//2, 455, COLOR_DIM, center=True)

        pygame.display.flip()
        self.clock.tick(TARGET_FPS)

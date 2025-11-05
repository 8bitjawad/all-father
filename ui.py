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
        self.font_big = pygame.font.Font(str(f/"Orbitron-Bold.ttf"), 72)
        self.font_med = pygame.font.Font(str(f/"ShareTechMono-Regular.ttf"), 32)
        self.font_small = pygame.font.Font(str(f/"ShareTechMono-Regular.ttf"), 20)
        self.font_tiny = pygame.font.Font(str(f/"ShareTechMono-Regular.ttf"), 16)
        self.offset = 0
        self.pulse = 0  # for animations
        self.w, self.h = self.screen.get_size()

    def draw_text(self, text, font, x, y, color, center=False):
        surf = font.render(text, True, color)
        rect = surf.get_rect(center=(x, y)) if center else surf.get_rect(topleft=(x, y))
        self.screen.blit(surf, rect)
        return rect

    def draw_panel(self, x, y, w, h, border_color):
        """Draw a cyberpunk panel with glowing border"""
        pygame.draw.rect(self.screen, border_color, (x, y, w, h), 2)
        # Inner glow effect
        glow_color = (*border_color[:3], 30)
        for i in range(3):
            offset = i * 2
            pygame.draw.rect(self.screen, border_color, (x-offset, y-offset, w+offset*2, h+offset*2), 1)

    def draw_corner_brackets(self, x, y, w, h, size=15, color=COLOR_ACCENT):
        """Draw corner brackets around a section"""
        # Top-left
        pygame.draw.line(self.screen, color, (x, y), (x+size, y), 2)
        pygame.draw.line(self.screen, color, (x, y), (x, y+size), 2)
        # Top-right
        pygame.draw.line(self.screen, color, (x+w, y), (x+w-size, y), 2)
        pygame.draw.line(self.screen, color, (x+w, y), (x+w, y+size), 2)
        # Bottom-left
        pygame.draw.line(self.screen, color, (x, y+h), (x+size, y+h), 2)
        pygame.draw.line(self.screen, color, (x, y+h), (x, y+h-size), 2)
        # Bottom-right
        pygame.draw.line(self.screen, color, (x+w, y+h), (x+w-size, y+h), 2)
        pygame.draw.line(self.screen, color, (x+w, y+h), (x+w, y+h-size), 2)

    def render(self, data):
        self.screen.fill(COLOR_BG)
        self.pulse = (self.pulse + 1) % 60
        
        # Pulsing glow effect for neon text
        pulse_intensity = int(abs((self.pulse - 30) / 30.0) * 40)
        neon_pulse = (
            min(255, COLOR_NEON[0] + pulse_intensity),
            min(255, COLOR_NEON[1] + pulse_intensity),
            min(255, COLOR_NEON[2] + pulse_intensity)
        )

        now = datetime.now()
        clock_str = now.strftime("%H:%M:%S")
        date_str = now.strftime("%a • %d %b %Y")

        # === HEADER SECTION ===
        header_y = 30
        self.draw_text("◢ ALL-FATHER SYSTEM ◣", self.font_tiny, self.w//2, header_y, COLOR_ACCENT, center=True)
        
        # Main clock with glow
        clock_y = 90
        self.draw_text(clock_str, self.font_big, self.w//2, clock_y, neon_pulse, center=True)
        self.draw_text(date_str, self.font_small, self.w//2, clock_y + 60, COLOR_DIM, center=True)
        
        # Time-based greeting
        hour = now.hour
        if 5 <= hour < 12:
            greet = "Good Morning, Jawad"
        elif 12 <= hour < 18:
            greet = "Good Afternoon, Jawad"
        elif 18 <= hour < 22:
            greet = "Good Evening, Jawad"
        else:
            greet = "Working Late, Jawad?"

        self.draw_text(greet, self.font_small, self.w//2, clock_y + 90, COLOR_ACCENT, center=True)

        # Divider line
        pygame.draw.line(self.screen, COLOR_ACCENT, (50, 210), (self.w-50, 210), 2)

        # === MAIN CONTENT AREA ===
        content_y = 240
        left_col_x = 50
        right_col_x = self.w//2 + 30

        # === WEATHER PANEL (Left) ===
        weather_panel_w = self.w//2 - 80
        weather_panel_h = 180
        
        self.draw_corner_brackets(left_col_x, content_y, weather_panel_w, weather_panel_h)
        self.draw_text("[ WEATHER DATA ]", self.font_tiny, left_col_x + 10, content_y + 5, COLOR_ACCENT)
        
        w = data.get("weather", {})
        temp_y = content_y + 45
        self.draw_text(f"{w.get('temp','--')}°C", self.font_big, left_col_x + 20, temp_y, COLOR_NEON)
        self.draw_text(f"{w.get('desc','N/A').upper()}", self.font_small, left_col_x + 20, temp_y + 70, COLOR_NEON)
        self.draw_text(f"FEELS LIKE: {w.get('feels','--')}°C", self.font_tiny, left_col_x + 20, temp_y + 100, COLOR_DIM)
        self.draw_text(f"HUMIDITY: {w.get('humidity','--')}%", self.font_tiny, left_col_x + 20, temp_y + 120, COLOR_DIM)

        # === AQI PANEL (Right) ===
        self.draw_corner_brackets(right_col_x, content_y, weather_panel_w, weather_panel_h)
        self.draw_text("[ AIR QUALITY ]", self.font_tiny, right_col_x + 10, content_y + 5, COLOR_ACCENT)
        
        a = data.get("aqi", {})
        aqi_val = a.get('aqi', '--')
        aqi_cat = a.get('cat', 'UNKNOWN')
        
        # Color-code AQI
        aqi_color = COLOR_NEON
        if isinstance(aqi_val, (int, float)):
            if aqi_val > 150:
                aqi_color = (255, 50, 50)  # Red for unhealthy
            elif aqi_val > 100:
                aqi_color = (255, 165, 0)  # Orange for moderate
        
        aqi_y = content_y + 50
        self.draw_text(f"AQI: {aqi_val}", self.font_med, right_col_x + 20, aqi_y, aqi_color)
        self.draw_text(f"STATUS: {aqi_cat.upper()}", self.font_small, right_col_x + 20, aqi_y + 50, COLOR_NEON)

        # === NEWS SECTION ===
        news_y = content_y + weather_panel_h + 40
        news_panel_h = self.h - news_y - 80  # Dynamic height based on remaining space
        
        self.draw_corner_brackets(left_col_x, news_y, self.w - 100, news_panel_h)
        self.draw_text("[ LIVE HEADLINES ]", self.font_tiny, left_col_x + 10, news_y + 5, COLOR_ACCENT)
        
        news = data.get("news", [])
        if not news:
            self.draw_text(">> NO DATA STREAM <<", self.font_small, left_col_x + 20, news_y + 40, COLOR_DIM)
        else:
            y = news_y + 40
            max_width = self.w - 140  # Leave margin
            
            for i, headline in enumerate(news[:5], 1):  # Show top 5
                # Word wrap for long headlines
                words = headline.split()
                line = f"▸ "
                
                for word in words:
                    test_line = line + word + " "
                    test_surf = self.font_small.render(test_line, True, COLOR_NEON)
                    
                    if test_surf.get_width() > max_width:
                        self.draw_text(line, self.font_small, left_col_x + 20, y, COLOR_NEON)
                        y += 30
                        line = "  " + word + " "
                    else:
                        line = test_line
                
                if line.strip():
                    self.draw_text(line, self.font_small, left_col_x + 20, y, COLOR_NEON)
                    y += 35
                
                # Check if we're running out of space
                if y > news_y + news_panel_h - 40:
                    break

        # === FOOTER STATUS BAR ===
        footer_y = self.h - 40
        pygame.draw.line(self.screen, COLOR_ACCENT, (30, footer_y), (self.w-30, footer_y), 2)
        
        status_parts = [
            f"SYS: ONLINE",
            f"MODE: CYBERPUNK",
            f"FPS: {int(self.clock.get_fps())}",
            f"v2.0"
        ]
        status_text = " | ".join(status_parts)
        self.draw_text(status_text, self.font_tiny, self.w//2, footer_y + 15, COLOR_DIM, center=True)

        # Animated corner indicators
        corner_size = 8
        pygame.draw.circle(self.screen, neon_pulse, (20, 20), corner_size)
        pygame.draw.circle(self.screen, neon_pulse, (self.w-20, 20), corner_size)
        pygame.draw.circle(self.screen, neon_pulse, (20, self.h-20), corner_size)
        pygame.draw.circle(self.screen, neon_pulse, (self.w-20, self.h-20), corner_size)

        pygame.display.flip()
        self.clock.tick(TARGET_FPS)
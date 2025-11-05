import os, sys, time, pygame
from config import WINDOW_SIZE, COLOR_BG, COLOR_NEON, COLOR_ACCENT, FULLSCREEN

def boot_animation():
    pygame.init()
    flags = pygame.FULLSCREEN if FULLSCREEN else 0
    screen = pygame.display.set_mode(WINDOW_SIZE, flags)
    pygame.display.set_caption("All-Father SYSTEM BOOT")
    screen.fill(COLOR_BG)
    pygame.display.flip()

    # Load fonts with fallback to default
    try:
        font_large = pygame.font.Font("assets/fonts/Orbitron-Bold.ttf", 72)
    except:
        print("Warning: Orbitron font not found, using default")
        font_large = pygame.font.Font(None, 72)
    
    try:
        font_small = pygame.font.Font("assets/fonts/ShareTechMono-Regular.ttf", 22)
    except:
        print("Warning: ShareTechMono font not found, using default")
        font_small = pygame.font.Font(None, 22)

    def draw_text(text, y, color):
        surf = font_small.render(text, True, color)
        rect = surf.get_rect(center=(screen.get_width()//2, y))
        screen.blit(surf, rect)
        pygame.display.flip()

    # Sequence lines
    boot_lines = [
        "[ All-Father SYSTEM INITIALIZING... ]",
        "> Loading neural matrix...",
        "> Establishing data channels...",
        "> Syncing weather and AQI modules...",
        "> Initializing voice interface...",
        "> Rendering cyber display...",
        "> LINK STABLE. SYSTEM ONLINE.",
    ]

    # Flicker the All-Father logo
    logo_surf = font_large.render("All-Father", True, COLOR_NEON)
    logo_rect = logo_surf.get_rect(center=(screen.get_width()//2, screen.get_height()//2 - 50))
    
    for i in range(5):
        # Check for quit events during animation
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        
        screen.fill(COLOR_BG)
        if i % 2 == 0:
            screen.blit(logo_surf, logo_rect)
        pygame.display.flip()
        time.sleep(0.2)

    # Type out boot lines one by one
    screen.fill(COLOR_BG)
    screen.blit(logo_surf, logo_rect)
    pygame.display.flip()
    time.sleep(0.5)

    y = screen.get_height()//2 + 40
    for line in boot_lines:
        # Check for quit events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        
        draw_text(line, y, COLOR_ACCENT)
        y += 28
        time.sleep(0.4)

    # Pause before returning (DON'T quit pygame here)
    time.sleep(1)
    screen.fill(COLOR_BG)
    pygame.display.flip()
    
    # Return the screen object instead of quitting
    return screen

# If running standalone for testing
if __name__ == "__main__":
    screen = boot_animation()
    if screen:
        # Keep window open for testing
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
        pygame.quit()
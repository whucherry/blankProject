#12-3
import pygame
import sys
from setting import Settings
from rocket import Rocket


def run_game():
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode((ai_settings.screen_width,ai_settings.screen_height))
    pygame.display.set_caption("Rocket Moving")
    rocket = Rocket(screen)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
        screen.fill(ai_settings.bg_color)
        rocket.blitme()
        pygame.display.flip()
run_game()
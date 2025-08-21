#12-2
import pygame
class Rocket():
    def __init__(self,screen):
        self.screen = screen
        self.image = pygame.image.load("rocket/images/rocket.bmp")
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()
        self.rect.centerx = 600
        self.rect.bottom = 400
    def blitme(self):
        self.screen.blit(self.image,self.rect)
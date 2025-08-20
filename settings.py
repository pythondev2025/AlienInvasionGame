import pygame


class Settings:
    def __init__(self):
        # screen settings
        pygame.init()
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)     # (0, 0), pygame.FULLSCREEN
        self.width = self.screen.get_rect().width
        self.height = self.screen.get_rect().height
        pygame.display.set_caption("Alien Invasion")
        self.bg = pygame.image.load("images/bg_image.bmp").convert_alpha()
        self.bg.set_alpha(128)
        self.bg = pygame.transform.scale(self.bg, (self.width, self.height))
        # self.screen = self.screen.fill((0, 0, 0, 0))
        self.rect = self.bg.get_rect()
        self.screen_rect = self.screen.get_rect()
        self.rect.topleft = self.screen_rect.topleft

        # bullet settings
        self.bullet_speed = 10
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (220, 20, 60)
        self.bullets_allowed = 15

        # alien settings
        self.alien_speed = 0.3
        self.fleet_drop_speed = 0.5
        self.fleet_direction = 1

    def refresh(self):
        self.screen.blit(self.bg, self.rect)

import pygame


class Ship:
    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.ship_image = pygame.image.load("images/ship.bmp")
        self.ship_rect = self.ship_image.get_rect()
        self.ship_rect.midbottom = self.screen_rect.midbottom
        self.moving_right = False
        self.moving_left = False

    def update(self):
        if self.moving_right and self.ship_rect.right < self.screen_rect.right:
            self.ship_rect.x += 14
        if self.moving_left and self.ship_rect.left > self.screen_rect.left:
            self.ship_rect.x -= 14

    def blitme(self):
        self.screen.blit(self.ship_image, self.ship_rect)

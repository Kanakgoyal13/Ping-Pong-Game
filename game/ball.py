import pygame
import random

class Ball(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((20, 20))
        self.image.fill((255, 255, 255))
        self.rect = self.image.get_rect(center=(x, y))
        self.velocity_x = random.choice([-6, 6])
        self.velocity_y = random.choice([-6, 6])

    def move(self):
        self.rect.x += self.velocity_x
        self.rect.y += self.velocity_y

    def reset(self):
        self.rect.center = (400, 300)
        self.velocity_x = random.choice([-6, 6])
        self.velocity_y = random.choice([-6, 6])
import pygame
import random

class Ball(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((20, 20))
        self.image.fill((255, 255, 255))
        self.rect = self.image.get_rect(center=(x, y))
        self.velocity_x = random.choice([-6, 6])
        self.velocity_y = random.choice([-6, 6])

    def move(self):
        self.rect.x += self.velocity_x
        self.rect.y += self.velocity_y

    def reset(self):
        self.rect.center = (400, 300)
        self.velocity_x = random.choice([-6, 6])
        self.velocity_y = random.choice([-6, 6])

import pygame
from game.paddle import Paddle
from game.ball import Ball

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height

        # Create paddles and ball
        self.player = Paddle(30, height // 2 - 60)
        self.ai = Paddle(width - 40, height // 2 - 60)
        self.ball = Ball(width // 2, height // 2)

        self.all_sprites = pygame.sprite.Group(self.player, self.ai, self.ball)

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-8)
        elif keys[pygame.K_s]:
            self.player.move(8)

    def update(self):
        event_type = None
        result = None

        # Ball movement
        self.ball.move()

        # --- Collision Fix (Task 1) ---
        if self.ball.rect.colliderect(self.player.rect):
            self.ball.velocity_x = abs(self.ball.velocity_x)
            event_type = "paddle_hit"
        elif self.ball.rect.colliderect(self.ai.rect):
            self.ball.velocity_x = -abs(self.ball.velocity_x)
            event_type = "paddle_hit"

        # Ball bounces off top/bottom walls
        if self.ball.rect.top <= 0 or self.ball.rect.bottom >= self.height:
            self.ball.velocity_y *= -1
            event_type = "wall_hit"

        # AI movement (follows ball)
        if self.ball.rect.centery > self.ai.rect.centery:
            self.ai.move(6)
        elif self.ball.rect.centery < self.ai.rect.centery:
            self.ai.move(-6)

        # Check for scoring
        if self.ball.rect.left <= 0:
            result = "ai"
            event_type = "score"
            self.ball.reset()
        elif self.ball.rect.right >= self.width:
            result = "player"
            event_type = "score"
            self.ball.reset()

        return result, event_type

    def render(self, screen):
        self.all_sprites.draw(screen)

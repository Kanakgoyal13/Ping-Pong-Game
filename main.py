import pygame
from game.game_engine import GameEngine

# Initialize pygame
pygame.init()
pygame.mixer.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Fonts
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 72)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Game engine instance
engine = GameEngine(WIDTH, HEIGHT)

import os

base_path = os.path.dirname(__file__)
paddle_hit_sound = pygame.mixer.Sound(os.path.join(base_path, "sounds/paddle_hit.wav"))
wall_hit_sound = pygame.mixer.Sound(os.path.join(base_path, "sounds/wall_bounce.wav"))
score_sound = pygame.mixer.Sound(os.path.join(base_path, "sounds/score.wav"))

def show_score(player_score, ai_score):
    score_text = font.render(f"Player: {player_score}   AI: {ai_score}", True, WHITE)
    SCREEN.blit(score_text, (WIDTH // 2 - 120, 20))

def show_message(message):
    SCREEN.fill(BLACK)
    text = big_font.render(message, True, WHITE)
    SCREEN.blit(text, (WIDTH // 2 - 150, HEIGHT // 2 - 50))
    pygame.display.flip()
    pygame.time.delay(2000)

def replay_menu():
    SCREEN.fill(BLACK)
    text = font.render("Press 3, 5, or 7 for Best Of | ESC to Exit", True, WHITE)
    SCREEN.blit(text, (WIDTH // 2 - 220, HEIGHT // 2))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_3:
                    return 2  # Best of 3 (first to 2)
                elif event.key == pygame.K_5:
                    return 3
                elif event.key == pygame.K_7:
                    return 4
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()

def main():
    running = True
    player_score = 0
    ai_score = 0
    winning_score = 5

    while running:
        SCREEN.fill(BLACK)

        # Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Game Logic
        engine.handle_input()
        result, event_type = engine.update()

        # Play sounds
        if event_type == "paddle_hit":
            paddle_hit_sound.play()
        elif event_type == "wall_hit":
            wall_hit_sound.play()
        elif event_type == "score":
            score_sound.play()

        # Update score
        if result == "player":
            player_score += 1
        elif result == "ai":
            ai_score += 1

        # Draw elements
        engine.render(SCREEN)
        show_score(player_score, ai_score)

        # Check for winner
        if player_score >= winning_score:
            show_message("Player Wins!")
            winning_score = replay_menu()
            player_score = 0
            ai_score = 0
        elif ai_score >= winning_score:
            show_message("AI Wins!")
            winning_score = replay_menu()
            player_score = 0
            ai_score = 0

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()

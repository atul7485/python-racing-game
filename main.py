import pygame
import random

pygame.init()

# Screen
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racing Game")

# Colors
ROAD = (30, 30, 30)
WHITE = (255, 255, 255)
RED = (220, 0, 0)
BLUE = (0, 0, 220)
BLACK = (0, 0, 0)

# Player
car_x = 370
car_y = 480
car_speed = 10

# Enemy
enemy_x = random.choice([150, 370, 590])
enemy_y = -120
enemy_speed = 10


# Score
score = 0
font = pygame.font.Font(None, 40)

clock = pygame.time.Clock()

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Controls
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        car_x -= car_speed

    if keys[pygame.K_RIGHT]:
        car_x += car_speed

    if keys[pygame.K_UP]:
        car_y -= car_speed

    if keys[pygame.K_DOWN]:
        car_y += car_speed

    # Boundaries
    if car_x < 0:
        car_x = 0

    if car_x > WIDTH - 60:
        car_x = WIDTH - 60

    if car_y < 0:
        car_y = 0

    if car_y > HEIGHT - 100:
        car_y = HEIGHT - 100

    # Enemy movement
    enemy_y += enemy_speed

    if enemy_y > HEIGHT:
        enemy_y = -120
        enemy_x = random.choice([150, 370, 590])
        score += 1

        if score % 5 == 0:
            enemy_speed += 1

    # Collision
    player_rect = pygame.Rect(car_x, car_y, 60, 100)
    enemy_rect = pygame.Rect(enemy_x, enemy_y, 60, 100)

    if player_rect.colliderect(enemy_rect):
        print("GAME OVER")
        print("FINAL SCORE:", score)
        running = False

    # Background
    screen.fill(ROAD)

    # Road lines
    pygame.draw.line(screen, WHITE, (266, 0), (266, HEIGHT), 8)
    pygame.draw.line(screen, WHITE, (533, 0), (533, HEIGHT), 8)

    # Player car
    pygame.draw.rect(screen, RED, (car_x, car_y, 60, 100), border_radius=10)

    # Windows
    pygame.draw.rect(screen, BLACK, (car_x + 10, car_y + 15, 40, 25))

    # Wheels
    pygame.draw.circle(screen, BLACK, (car_x + 8, car_y + 20), 8)
    pygame.draw.circle(screen, BLACK, (car_x + 52, car_y + 20), 8)
    pygame.draw.circle(screen, BLACK, (car_x + 8, car_y + 80), 8)
    pygame.draw.circle(screen, BLACK, (car_x + 52, car_y + 80), 8)

    # Enemy car
    pygame.draw.rect(screen, BLUE, (enemy_x, enemy_y, 60, 100), border_radius=10)

    pygame.draw.rect(screen, BLACK, (enemy_x + 10, enemy_y + 15, 40, 25))

    pygame.draw.circle(screen, BLACK, (enemy_x + 8, enemy_y + 20), 8)
    pygame.draw.circle(screen, BLACK, (enemy_x + 52, enemy_y + 20), 8)
    pygame.draw.circle(screen, BLACK, (enemy_x + 8, enemy_y + 80), 8)
    pygame.draw.circle(screen, BLACK, (enemy_x + 52, enemy_y + 80), 8)

    # Score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()
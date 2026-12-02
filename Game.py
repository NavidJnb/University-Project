import pygame
import sys

pygame.init()

# ساخت صفحه بازی
screen = pygame.display.set_mode((600, 500))
pygame.display.set_caption("Breakout Game")

clock = pygame.time.Clock()

# رنگ ها
white = (255, 255, 255)
blue = (0, 0, 255)
red = (255, 0, 0)
black = (0, 0, 0)

# صفحه متحرک
player = pygame.Rect(250, 450, 100, 15)

# توپ
ball = pygame.Rect(290, 300, 15, 15)
ball_x = 4
ball_y = -4

# ساخت آجرها
bricks = []

for i in range(5):
    for j in range(8):
        brick = pygame.Rect(j * 73 + 10, i * 30 + 30, 65, 20)
        bricks.append(brick)

# حلقه اصلی بازی
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # کنترل صفحه
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= 6

    if keys[pygame.K_RIGHT]:
        player.x += 6

    if player.left < 0:
        player.left = 0

    if player.right > 600:
        player.right = 600

    # حرکت توپ
    ball.x += ball_x
    ball.y += ball_y

    # برخورد با دیوارها
    if ball.left <= 0 or ball.right >= 600:
        ball_x = -ball_x

    if ball.top <= 0:
        ball_y = -ball_y

    # برخورد توپ با صفحه
    if ball.colliderect(player):
        ball_y = -abs(ball_y)

    # برخورد توپ با آجرها
    for brick in bricks:
        if ball.colliderect(brick):
            ball_y = -ball_y
            bricks.remove(brick)
            break

    # پایان بازی
    if ball.bottom >= 500:
        running = False

    # پاک کردن صفحه
    screen.fill(black)

    # رسم صفحه و توپ
    pygame.draw.rect(screen, blue, player)
    pygame.draw.ellipse(screen, white, ball)

    # رسم آجرها
    for brick in bricks:
        pygame.draw.rect(screen, red, brick)

    pygame.display.update()

    clock.tick(60)

pygame.quit()
sys.exit()
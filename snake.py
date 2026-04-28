import pygame
import random
import sys

pygame.init()

cell = 20
cols = 30
rows = 20
w = cols * cell
h = rows * cell

screen = pygame.display.set_mode((w, h))
pygame.display.set_caption("snake")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

black = (0, 0, 0)
white = (255, 255, 255)
green = (0, 180, 0)
red = (220, 50, 50)
blue = (50, 100, 220)
gray = (60, 60, 60)

# walls
walls = []
for x in range(5, 10):
    walls.append((x, 5))

for y in range(8, 13):
    walls.append((15, y))


def new_food():
    while True:
        x = random.randint(0, cols - 1)
        y = random.randint(0, rows - 1)

        # food shouldnt be on snake or wall
        if (x, y) not in snake and (x, y) not in walls:
            weight = random.choice([1, 2, 3])
            timer = random.randint(120, 220)
            return [x, y, weight, timer]


def reset_game():
    global snake, dx, dy, score, level, speed, food, gameover, pause, grow

    snake = [(7, 10), (6, 10), (5, 10)]
    dx = 1
    dy = 0

    score = 0
    level = 1
    speed = 8
    grow = 0

    gameover = False
    pause = False

    food = new_food()


reset_game()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

            if event.key == pygame.K_r:
                reset_game()

            if event.key == pygame.K_p and not gameover:
                pause = not pause

            if not pause and not gameover:
                if event.key == pygame.K_UP and dy != 1:
                    dx, dy = 0, -1
                if event.key == pygame.K_DOWN and dy != -1:
                    dx, dy = 0, 1
                if event.key == pygame.K_LEFT and dx != 1:
                    dx, dy = -1, 0
                if event.key == pygame.K_RIGHT and dx != -1:
                    dx, dy = 1, 0

    if not pause and not gameover:
        hx, hy = snake[0]
        newhead = (hx + dx, hy + dy)

        # border collsn
        if newhead[0] < 0 or newhead[0] >= cols or newhead[1] < 0 or newhead[1] >= rows:
            gameover = True

        # wall collsn
        elif newhead in walls:
            gameover = True

        # self collision
        elif newhead in snake[:-1]:
            gameover = True

        else:
            snake.insert(0, newhead)

            # food timer
            food[3] -= 1
            if food[3] <= 0:
                food = new_food()

            # eating food
            if newhead[0] == food[0] and newhead[1] == food[1]:
                score += food[2]
                grow += food[2]      # snake grows depending on food weight
                food = new_food()

                if score >= 5:
                    level = 2
                    speed = 9
                if score >= 10:
                    level = 3
                    speed = 10
                if score >= 15:
                    level = 4
                    speed = 11

            else:
                # if grow > 0, snake does not remove tail
                if grow > 0:
                    grow -= 1
                else:
                    snake.pop()

    # draw
    screen.fill(black)

    # grid
    for x in range(0, w, cell):
        pygame.draw.line(screen, gray, (x, 0), (x, h))
    for y in range(0, h, cell):
        pygame.draw.line(screen, gray, (0, y), (w, y))

    # walls
    for wx, wy in walls:
        pygame.draw.rect(screen, blue, (wx * cell, wy * cell, cell, cell))

    # food
    pygame.draw.rect(screen, red, (food[0] * cell, food[1] * cell, cell, cell))
    food_weight_text = font.render(str(food[2]), True, white)
    screen.blit(food_weight_text, (food[0] * cell + 4, food[1] * cell - 2))

    # snake
    for i, part in enumerate(snake):
        x, y = part
        if i == 0:
            pygame.draw.rect(screen, green, (x * cell, y * cell, cell, cell))
        else:
            pygame.draw.rect(screen, green, (x * cell, y * cell, cell, cell))
    # text
    scoretext = font.render("score: " + str(score), True, white)
    leveltext = font.render("level: " + str(level), True, white)
    timertext = font.render("food time: " + str(food[3]), True, white)

    screen.blit(scoretext, (10, 10))
    screen.blit(leveltext, (10, 40))
    screen.blit(timertext, (10, 70))

    if pause:
        pausetext = font.render("PAUSE", True, white)
        screen.blit(pausetext, (w // 2 - 35, h // 2))

    if gameover:
        overtext = font.render("GAMEOVER", True, white)
        restarttext = font.render("R - RESTART", True, white)
        exittext = font.render("ESC - EXIT", True, white)

        screen.blit(overtext, (w // 2 - 65, h // 2 - 40))
        screen.blit(restarttext, (w // 2 - 65, h // 2))
        screen.blit(exittext, (w // 2 - 65, h // 2 + 35))

    pygame.display.update()
    clock.tick(speed)
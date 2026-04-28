import pygame
import sys
import math

pygame.init()

w = 900
h = 650
top = 80

screen = pygame.display.set_mode((w, h))
pygame.display.set_caption("paint")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 20)

# colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)
green = (0, 180, 0)
blue = (0, 100, 255)
yellow = (255, 200, 0)
gray = (180, 180, 180)
dark = (90, 90, 90)

canvas = pygame.Surface((w, h - top))
canvas.fill(white)

tool = "brush"
color = black
size = 10

drawing = False
start_pos = None
last_pos = None
now_pos = None


def draw_line(p1, p2, draw_color, draw_size):
    x1, y1 = p1
    x2, y2 = p2

    if y1 > top and y2 > top:
        pygame.draw.line(
            canvas,
            draw_color,
            (x1, y1 - top),
            (x2, y2 - top),
            draw_size
        )


def draw_shape(start, end):
    x1, y1 = start
    x2, y2 = end

    y1 -= top
    y2 -= top

    # rectangle
    if tool == "rect":
        rect = pygame.Rect(min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1))
        pygame.draw.rect(canvas, color, rect, 3)

    # circle
    elif tool == "circle":
        r = int(math.dist((x1, y1), (x2, y2)))
        pygame.draw.circle(canvas, color, (x1, y1), r, 3)

    # square
    elif tool == "square":
        side = min(abs(x2 - x1), abs(y2 - y1))

        if x2 < x1:
            x1 -= side
        if y2 < y1:
            y1 -= side

        pygame.draw.rect(canvas, color, (x1, y1, side, side), 3)

    # right triangle
    elif tool == "right_triangle":
        points = [(x1, y1), (x1, y2), (x2, y2)]
        pygame.draw.polygon(canvas, color, points, 3)

    # equilateral triangle
    elif tool == "eq_triangle":
        side = abs(x2 - x1)
        height_tri = int(side * 0.86)

        if x2 >= x1:
            points = [(x1, y1), (x1 + side, y1), (x1 + side // 2, y1 - height_tri)]
        else:
            points = [(x1, y1), (x1 - side, y1), (x1 - side // 2, y1 - height_tri)]

        pygame.draw.polygon(canvas, color, points, 3)

    # rhombus
    elif tool == "rhombus":
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2
        points = [(cx, y1), (x2, cy), (cx, y2), (x1, cy)]
        pygame.draw.polygon(canvas, color, points, 3)


def draw_menu():
    pygame.draw.rect(screen, gray, (0, 0, w, top))

    text1 = font.render("B brush | E eraser | R rect | C circle | S square", True, black)
    text2 = font.render("T right triangle | Y eq triangle | H rhombus | SPACE clear", True, black)
    text3 = font.render("Colors: 1 black  2 red  3 green  4 blue  5 yellow", True, black)
    text4 = font.render("Tool: " + tool, True, black)

    screen.blit(text1, (10, 5))
    screen.blit(text2, (10, 28))
    screen.blit(text3, (10, 51))
    screen.blit(text4, (650, 28))


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # keyboard
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_b:
                tool = "brush"
            if event.key == pygame.K_e:
                tool = "eraser"
            if event.key == pygame.K_r:
                tool = "rect"
            if event.key == pygame.K_c:
                tool = "circle"
            if event.key == pygame.K_s:
                tool = "square"
            if event.key == pygame.K_t:
                tool = "right_triangle"
            if event.key == pygame.K_y:
                tool = "eq_triangle"
            if event.key == pygame.K_h:
                tool = "rhombus"
            if event.key == pygame.K_SPACE:
                canvas.fill(white)

            # colors
            if event.key == pygame.K_1:
                color = black
            if event.key == pygame.K_2:
                color = red
            if event.key == pygame.K_3:
                color = green
            if event.key == pygame.K_4:
                color = blue
            if event.key == pygame.K_5:
                color = yellow

        # mouse down
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.pos[1] > top:
                drawing = True
                start_pos = event.pos
                last_pos = event.pos
                now_pos = event.pos

                if tool == "brush":
                    pygame.draw.circle(canvas, color, (event.pos[0], event.pos[1] - top), size)

                if tool == "eraser":
                    pygame.draw.circle(canvas, white, (event.pos[0], event.pos[1] - top), size * 2)

        # mouse move
        if event.type == pygame.MOUSEMOTION:
            now_pos = event.pos

            if drawing:
                if tool == "brush":
                    draw_line(last_pos, event.pos, color, size * 2)

                if tool == "eraser":
                    draw_line(last_pos, event.pos, white, size * 4)

                last_pos = event.pos

        # mouse up
        if event.type == pygame.MOUSEBUTTONUP:
            if drawing:
                if tool in ["rect", "circle", "square", "right_triangle", "eq_triangle", "rhombus"]:
                    draw_shape(start_pos, event.pos)

            drawing = False
            start_pos = None
            last_pos = None
            now_pos = None

    screen.fill(dark)
    draw_menu()
    screen.blit(canvas, (0, top))

    pygame.display.update()
    clock.tick(60)
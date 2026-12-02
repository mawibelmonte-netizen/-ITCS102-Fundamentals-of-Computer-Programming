# ============================================================
#  MAWI'S ULTIMATE SNAKE GAME (pygame)
# ============================================================

import random
import pygame

# ============================================================
#  GAME SETTINGS
# ============================================================
GAME_TITLE = "MAWI'S Ultimate Snake"

CELL_SIZE = 25
GRID_WIDTH = 32
GRID_HEIGHT = 24

START_SPEED = 15
START_LENGTH = 3

POINTS_PER_FOOD = 1
GROW_PER_FOOD = 1

WALLS_KILL = False

BACKGROUND_COLOR = (20, 24, 38)
GRID_COLOR = (32, 38, 56)

HEAD_COLOR = (50, 150, 80)
FOOD_COLOR = (235, 80, 80)
TEXT_COLOR = (240, 240, 240)

SNAKE_COLORS = [
    (255, 200, 0),
    (0, 255, 100),
    (0, 200, 255),
    (255, 100, 255),
    (255, 150, 0),
]

# ============================================================
#  SETUP
# ============================================================
pygame.init()

WIDTH = CELL_SIZE * GRID_WIDTH
HEIGHT = CELL_SIZE * GRID_HEIGHT

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(GAME_TITLE)

clock = pygame.time.Clock()
font = pygame.font.Font(None, 34)

# ============================================================
#  FUNCTIONS
# ============================================================

def new_game():
    start_x = GRID_WIDTH // 2
    start_y = GRID_HEIGHT // 2

    snake = []

    for i in range(START_LENGTH):
        snake.append((start_x - i, start_y))

    direction = (1, 0)

    food = place_food(snake)

    return snake, direction, food, 0, 0


def place_food(snake):
    while True:
        spot = (
            random.randint(0, GRID_WIDTH - 1),
            random.randint(0, GRID_HEIGHT - 1)
        )

        if spot not in snake:
            return spot


def draw_square(position, color):
    x, y = position

    rect = pygame.Rect(
        x * CELL_SIZE,
        y * CELL_SIZE,
        CELL_SIZE,
        CELL_SIZE
    )

    pygame.draw.rect(screen, color, rect, border_radius=5)


def draw_text(text, y):
    image = font.render(text, True, TEXT_COLOR)

    screen.blit(
        image,
        (WIDTH // 2 - image.get_width() // 2, y)
    )


def draw_game(snake, food, score, speed, snake_color):

    screen.fill(BACKGROUND_COLOR)

    # Grid
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))

    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))

    # Food
    draw_square(food, FOOD_COLOR)

    # Snake body
    for part in snake[1:]:
        draw_square(part, snake_color)

    # Snake head
    head_x, head_y = snake[0]

    head_rect = pygame.Rect(
        head_x * CELL_SIZE,
        head_y * CELL_SIZE,
        CELL_SIZE,
        CELL_SIZE
    )

    pygame.draw.rect(
        screen,
        HEAD_COLOR,
        head_rect,
        border_radius=8
    )

    # Eyes
    pygame.draw.circle(
        screen,
        (255, 255, 255),
        (head_rect.x + 8, head_rect.y + 8),
        2
    )

    pygame.draw.circle(
        screen,
        (255, 255, 255),
        (head_rect.x + 17, head_rect.y + 8),
        2
    )

    draw_text("Score: " + str(score), 10)
    draw_text("Speed: " + str(speed), 40)


# ============================================================
#  START SCREEN
# ============================================================

waiting = True

while waiting:

    screen.fill(BACKGROUND_COLOR)

    draw_text("WELCOME TO", HEIGHT // 2 - 80)
    draw_text("MAWI'S ULTIMATE SNAKE", HEIGHT // 2 - 30)
    draw_text("Press SPACE to Start", HEIGHT // 2 + 30)

    pygame.display.flip()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                waiting = False

# ============================================================
#  GAME VARIABLES
# ============================================================

snake, direction, food, score, grow = new_game()

game_over = False
running = True
paused = False

high_score = 0

speed = START_SPEED

snake_color = random.choice(SNAKE_COLORS)

# ============================================================
#  MAIN GAME LOOP
# ============================================================

while running:

    # --------------------------------------------------------
    # EVENTS
    # --------------------------------------------------------
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_p:
                paused = not paused

            if game_over:

                if event.key == pygame.K_r:

                    snake, direction, food, score, grow = new_game()

                    game_over = False

                    speed = START_SPEED

                    snake_color = random.choice(SNAKE_COLORS)

                elif event.key == pygame.K_q:
                    running = False

            elif event.key in (pygame.K_UP, pygame.K_w) and direction != (0, 1):
                direction = (0, -1)

            elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -1):
                direction = (0, 1)

            elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != (1, 0):
                direction = (-1, 0)

            elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-1, 0):
                direction = (1, 0)

    # --------------------------------------------------------
    # UPDATE
    # --------------------------------------------------------
    if not game_over and not paused:

        head_x, head_y = snake[0]

        new_head = (
            head_x + direction[0],
            head_y + direction[1]
        )

        if WALLS_KILL:

            if (
                new_head[0] < 0
                or new_head[0] >= GRID_WIDTH
                or new_head[1] < 0
                or new_head[1] >= GRID_HEIGHT
            ):
                game_over = True

        else:

            new_head = (
                new_head[0] % GRID_WIDTH,
                new_head[1] % GRID_HEIGHT
            )

        if new_head in snake:
            game_over = True

        if not game_over:

            snake.insert(0, new_head)

            if new_head == food:

                score += POINTS_PER_FOOD
                grow += GROW_PER_FOOD

                food = place_food(snake)

                speed += 1

                snake_color = random.choice(SNAKE_COLORS)

                # Bonus points every 5 foods
                if score % 5 == 0:
                    score += 2

            if grow > 0:

                grow -= 1

            else:

                snake.pop()

    # --------------------------------------------------------
    # DRAW
    # --------------------------------------------------------
    draw_game(
        snake,
        food,
        score,
        speed,
        snake_color
    )

    if score > high_score:
        high_score = score

    draw_text("Best: " + str(high_score), 70)

    if paused:
        draw_text("PAUSED - Press P", HEIGHT // 2)

    if game_over:

        draw_text(
            "GAME OVER!",
            HEIGHT // 2 - 80
        )

        draw_text(
            "Final Score: " + str(score),
            HEIGHT // 2 - 40
        )

        draw_text(
            "Press R to Restart",
            HEIGHT // 2 + 10
        )

        draw_text(
            "Press Q to Quit",
            HEIGHT // 2 + 50
        )

    pygame.display.flip()

    clock.tick(speed)

pygame.quit()
import pygame
import random
import sys

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Сбор монет")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 65)

WHITE = (255, 255, 255)
BLUE = (50, 150, 255)
YELLOW = (255, 220, 0)
RED = (255, 60, 60)
DARK = (30, 30, 40)
GREEN = (50, 200, 100)
GRAY = (100, 100, 110)

state = "menu"

unlocked_level = 1
completed_levels = []
current_level = 1

score = 0
lives = 3

player = pygame.Rect(380, 280, 40, 40)
coin = pygame.Rect(200, 200, 25, 25)

enemies = []
enemy_speeds = []

last_hit = 0


def create_coin():
    while True:
        new_coin = pygame.Rect(
            random.randint(20, WIDTH - 45),
            random.randint(70, HEIGHT - 45),
            25,
            25
        )

        if not new_coin.colliderect(player):
            return new_coin


def create_enemy():
    enemy = pygame.Rect(
        random.randint(50, WIDTH - 50),
        random.randint(80, HEIGHT - 50),
        40,
        40
    )

    speed = 2 + current_level

    enemies.append(enemy)

    enemy_speeds.append([
        random.choice([-speed, speed]),
        random.choice([-speed, speed])
    ])


def start_level(level):
    global current_level, score, lives
    global player, coin, enemies, enemy_speeds
    global last_hit, state

    current_level = level
    score = 0
    lives = 3

    player = pygame.Rect(380, 280, 40, 40)
    coin = create_coin()

    enemies = []
    enemy_speeds = []

    for i in range(level + 1):
        create_enemy()

    last_hit = 0
    state = "game"


def draw_text(text, font_type, color, x, y):
    image = font_type.render(text, True, color)
    screen.blit(image, (x, y))


def draw_button(text, x, y, width, height, color):
    button = pygame.Rect(x, y, width, height)

    pygame.draw.rect(
        screen,
        color,
        button,
        border_radius=10
    )

    image = font.render(text, True, WHITE)
    image_rect = image.get_rect(center=button.center)

    screen.blit(image, image_rect)

    return button



running = True

while running:
    clock.tick(60)

    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            if state == "menu":

                if start_button.collidepoint(event.pos):
                    start_level(unlocked_level)

                elif levels_button.collidepoint(event.pos):
                    state = "levels"

            elif state == "levels":

                if back_button.collidepoint(event.pos):
                    state = "menu"

                for i in range(10):
                    x = 170 + (i % 5) * 100
                    y = 180 + (i // 5) * 110

                    button = pygame.Rect(x, y, 70, 70)

                    if button.collidepoint(event.pos):
                        level = i + 1

                        if level <= unlocked_level:
                            start_level(level)

            elif state == "level_complete":

                if next_button.collidepoint(event.pos):
                    start_level(current_level + 1)

                elif menu_button.collidepoint(event.pos):
                    state = "menu"

            elif state == "game_over":

                if replay_button.collidepoint(event.pos):
                    start_level(current_level)

                elif menu_button.collidepoint(event.pos):
                    state = "menu"

            elif state == "victory":

                if menu_button.collidepoint(event.pos):
                    state = "menu"

                elif replay_button.collidepoint(event.pos):
                    unlocked_level = 1
                    completed_levels.clear()
                    start_level(1)

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:

                if state in ["game", "levels"]:
                    state = "menu"

    if state == "game":

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= 5

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += 5

        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= 5

        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += 5

        player.clamp_ip(screen.get_rect())

        if player.colliderect(coin):
            score += 1
            coin = create_coin()

        if score >= 10:

            if current_level not in completed_levels:
                completed_levels.append(current_level)

            if current_level == 10:
                state = "victory"

            else:
                unlocked_level = max(
                    unlocked_level,
                    current_level + 1
                )

                state = "level_complete"

        for i, enemy in enumerate(enemies):

            enemy.x += enemy_speeds[i][0]
            enemy.y += enemy_speeds[i][1]

            if enemy.left <= 0 or enemy.right >= WIDTH:
                enemy_speeds[i][0] *= -1

            if enemy.top <= 60 or enemy.bottom >= HEIGHT:
                enemy_speeds[i][1] *= -1

            if player.colliderect(enemy):

                now = pygame.time.get_ticks()

                if now - last_hit > 1000:
                    lives -= 1
                    last_hit = now

                    player.x = 380
                    player.y = 280

                    if lives <= 0:
                        state = "game_over"

    screen.fill(DARK)

    if state == "menu":

        title = big_font.render(
            "СБОР МОНЕТ",
            True,
            YELLOW
        )

        screen.blit(
            title,
            title.get_rect(center=(400, 130))
        )

        start_button = draw_button(
            "Начать игру",
            275, 230, 250, 65,
            GREEN
        )

        levels_button = draw_button(
            "Выбор уровня",
            275, 330, 250, 65,
            BLUE
        )

        draw_text(
            f"Открыто уровней: {unlocked_level}/10",
            font,
            WHITE,
            285,
            440
        )

    elif state == "levels":

        title = big_font.render(
            "ВЫБОР УРОВНЯ",
            True,
            YELLOW
        )

        screen.blit(
            title,
            title.get_rect(center=(400, 90))
        )

        for i in range(10):

            x = 170 + (i % 5) * 100
            y = 180 + (i // 5) * 110

            if i + 1 <= unlocked_level:

                color = GREEN if i + 1 in completed_levels else BLUE

            else:
                color = GRAY

            button = pygame.Rect(x, y, 70, 70)

            pygame.draw.rect(
                screen,
                color,
                button,
                border_radius=10
            )

            number = font.render(str(i + 1), True, WHITE)

            screen.blit(
                number,
                number.get_rect(center=button.center)
            )

        back_button = draw_button(
            "Назад",
            300, 440, 200, 60,
            RED
        )

        draw_text(
            "Зелёный — пройден, серый — закрыт",
            font,
            WHITE,
            190,
            530
        )

    elif state == "game":

        pygame.draw.rect(screen, BLUE, player)
        pygame.draw.ellipse(screen, YELLOW, coin)

        for enemy in enemies:
            pygame.draw.rect(screen, RED, enemy)

        draw_text(
            f"Монеты: {score}/10",
            font,
            WHITE,
            20,
            15
        )

        draw_text(
            f"Жизни: {lives}/3",
            font,
            WHITE,
            300,
            15
        )

        draw_text(
            f"Уровень: {current_level}/10",
            font,
            WHITE,
            570,
            15
        )

    elif state == "level_complete":

        title = big_font.render(
            "УРОВЕНЬ ПРОЙДЕН!",
            True,
            GREEN
        )

        screen.blit(
            title,
            title.get_rect(center=(400, 200))
        )

        draw_text(
            f"Ты прошёл уровень {current_level}!",
            font,
            WHITE,
            265,
            280
        )

        draw_text(
            "Следующий уровень открыт!",
            font,
            YELLOW,
            240,
            330
        )

        next_button = draw_button(
            "Следующий уровень",
            240, 400, 320, 60,
            GREEN
        )

        menu_button = draw_button(
            "В меню",
            300, 490, 200, 55,
            BLUE
        )

    elif state == "game_over":

        title = big_font.render(
            "ИГРА ОКОНЧЕНА",
            True,
            RED
        )

        screen.blit(
            title,
            title.get_rect(center=(400, 200))
        )

        draw_text(
            f"Уровень: {current_level}",
            font,
            WHITE,
            330,
            280
        )

        replay_button = draw_button(
            "Повторить",
            300, 350, 200, 60,
            GREEN
        )

        menu_button = draw_button(
            "В меню",
            300, 440, 200, 60,
            BLUE
        )

    elif state == "victory":

        title = big_font.render(
            "ТЫ ПРОШЁЛ ВСЮ ИГРУ!",
            True,
            YELLOW
        )

        screen.blit(
            title,
            title.get_rect(center=(400, 220))
        )

        draw_text(
            "Все 10 уровней пройдены!",
            font,
            WHITE,
            250,
            300
        )

        menu_button = draw_button(
            "В меню",
            300, 400, 200, 60,
            GREEN
        )

        replay_button = draw_button(
            "Играть снова",
            300, 480, 200, 60,
            BLUE
        )

    pygame.display.flip()


pygame.quit()
sys.exit()
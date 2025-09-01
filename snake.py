import pygame
import random
import time
import math

# Инициализация Pygame
pygame.init()

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Настройки игры
WIDTH, HEIGHT = 600, 400
GRID_SIZE = 20
GRID_WIDTH = WIDTH // GRID_SIZE
GRID_HEIGHT = HEIGHT // GRID_SIZE
FPS = 10

# Создание окна
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Цветная змейка')
clock = pygame.time.Clock()


# Функция для генерации случайного цвета
def random_color():
    return (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))


def draw_grid():
    for x in range(0, WIDTH, GRID_SIZE):
        pygame.draw.line(screen, (40, 40, 40), (x, 0), (x, HEIGHT), 1)
    for y in range(0, HEIGHT, GRID_SIZE):
        pygame.draw.line(screen, (40, 40, 40), (0, y), (WIDTH, y), 1)


def game_loop():
    # Начальная позиция змейки
    snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
    direction = (1, 0)  # Начальное направление движения
    snake_color = (0, 200, 0)  # Начальный цвет змейки

    # Генерация еды
    food = (random.randint(0, GRID_WIDTH - 1),
            random.randint(0, GRID_HEIGHT - 1))

    # Переменная для отслеживания роста змейки
    grow = False
    growth_steps = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0, 1):
                    direction = (0, -1)
                elif event.key == pygame.K_DOWN and direction != (0, -1):
                    direction = (0, 1)
                elif event.key == pygame.K_LEFT and direction != (1, 0):
                    direction = (-1, 0)
                elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                    direction = (1, 0)

        # Движение змейки
        head_x, head_y = snake[0]
        new_head = (head_x + direction[0],
                    head_y + direction[1])

        # Проверка на столкновение с границами
        if (new_head[0] < 0 or new_head[0] >= GRID_WIDTH or
                new_head[1] < 0 or new_head[1] >= GRID_HEIGHT):
            break

        # Проверка на самопоедание
        if new_head in snake:
            break

        # Добавляем новую голову
        snake.insert(0, new_head)

        # Если змейка не растет, удаляем хвост
        if not grow:
            snake.pop()
        else:
            growth_steps += 1
            # После 3 шагов роста завершаем рост
            if growth_steps >= 3:
                grow = False
                growth_steps = 0

        # Проверка на съедание еды
        if new_head == food:
            food = (random.randint(0, GRID_WIDTH - 1),
                    random.randint(0, GRID_HEIGHT - 1))
            # Меняем цвет змейки
            snake_color = random_color()
            # Начинаем рост вперед
            grow = True
            growth_steps = 0

        # Отрисовка
        screen.fill(BLACK)
        draw_grid()

        # Рисуем еду
        pygame.draw.rect(screen, RED,
                         (food[0] * GRID_SIZE, food[1] * GRID_SIZE,
                          GRID_SIZE, GRID_SIZE))

        # Рисуем змейку с градиентом цвета
        for i, segment in enumerate(snake):
            # Создаем градиент от головы к хвосту
            color_factor = 1.0 - (i / len(snake)) * 0.5
            segment_color = (
                int(snake_color[0] * color_factor),
                int(snake_color[1] * color_factor),
                int(snake_color[2] * color_factor)
            )

            pygame.draw.rect(screen, segment_color,
                             (segment[0] * GRID_SIZE, segment[1] * GRID_SIZE,
                              GRID_SIZE, GRID_SIZE))

            # Рисуем глаза на голове
            if i == 0:
                # Определяем позиции глаз в зависимости от направления
                eye_size = GRID_SIZE // 5
                if direction == (1, 0):  # Вправо
                    eye1_pos = (segment[0] * GRID_SIZE + GRID_SIZE - eye_size * 2,
                                segment[1] * GRID_SIZE + eye_size * 2)
                    eye2_pos = (segment[0] * GRID_SIZE + GRID_SIZE - eye_size * 2,
                                segment[1] * GRID_SIZE + GRID_SIZE - eye_size * 3)
                elif direction == (-1, 0):  # Влево
                    eye1_pos = (segment[0] * GRID_SIZE + eye_size,
                                segment[1] * GRID_SIZE + eye_size * 2)
                    eye2_pos = (segment[0] * GRID_SIZE + eye_size,
                                segment[1] * GRID_SIZE + GRID_SIZE - eye_size * 3)
                elif direction == (0, -1):  # Вверх
                    eye1_pos = (segment[0] * GRID_SIZE + eye_size * 2,
                                segment[1] * GRID_SIZE + eye_size)
                    eye2_pos = (segment[0] * GRID_SIZE + GRID_SIZE - eye_size * 3,
                                segment[1] * GRID_SIZE + eye_size)
                else:  # Вниз
                    eye1_pos = (segment[0] * GRID_SIZE + eye_size * 2,
                                segment[1] * GRID_SIZE + GRID_SIZE - eye_size * 2)
                    eye2_pos = (segment[0] * GRID_SIZE + GRID_SIZE - eye_size * 3,
                                segment[1] * GRID_SIZE + GRID_SIZE - eye_size * 2)

                pygame.draw.rect(screen, BLACK, (*eye1_pos, eye_size, eye_size))
                pygame.draw.rect(screen, BLACK, (*eye2_pos, eye_size, eye_size))

        # Отображаем счет
        font = pygame.font.SysFont(None, 24)
        score_text = font.render(f"Счет: {len(snake)}", True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()
        clock.tick(FPS)

    # Конец игры
    font = pygame.font.SysFont(None, 50)
    text = font.render(f"Игра окончена! Счет: {len(snake)}", True, WHITE)
    screen.blit(text, (WIDTH // 2 - 180, HEIGHT // 2 - 25))
    pygame.display.flip()
    time.sleep(2)


game_loop()
pygame.quit()
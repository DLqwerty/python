import pygame
from snake import Snake
from apple import Apple


# Константы
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
CELL_SIZE = 20
FPS = 10

# Цвета
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)


def handle_keys(snake):
    """Обработка нажатий клавиш."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                snake.next_direction = (0, -1)
            elif event.key == pygame.K_DOWN:
                snake.next_direction = (0, 1)
            elif event.key == pygame.K_LEFT:
                snake.next_direction = (-1, 0)
            elif event.key == pygame.K_RIGHT:
                snake.next_direction = (1, 0)
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                quit()


def main():
    """Основной игровой цикл."""
    # Инициализация Pygame
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Изгиб Питона")
    clock = pygame.time.Clock()
    
    # Создание объектов
    snake = Snake()
    apple = Apple()
    
    # Основной игровой цикл
    while True:
        # Обработка событий
        handle_keys(snake)
        
        # Обновление направления змейки
        snake.update_direction()
        
        # Движение змейки
        snake.move()
        
        # Проверка съедения яблока
        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position()
            # Проверяем, чтобы яблоко не появилось на змейке
            while apple.position in snake.positions:
                apple.randomize_position()
        
        # Проверка столкновения с собой (самоукус)
        head = snake.get_head_position()
        if head in snake.positions[1:]:
            # Оставляем только голову
            snake.positions = [head]
            snake.length = 1
        
        # Отрисовка
        screen.fill(BLACK)  # Очистка экрана
        
        # Отрисовка змейки и яблока
        snake.draw(screen)
        apple.draw(screen)
        
        # Обновление экрана
        pygame.display.update()
        
        # Контроль FPS
        clock.tick(FPS)


if __name__ == "__main__":
    main()

import pygame
from game_object import GameObject


class Snake(GameObject):
    """
    Класс, представляющий змейку в игре.
    """
    
    def __init__(self):
        """Инициализация змейки."""
        super().__init__(body_color=(0, 255, 0))
        self.length = 1
        # Начальная позиция в центре экрана
        self.positions = [(320, 240)]
        self.direction = (1, 0)  # Движение вправо
        self.next_direction = None
    
    def update_direction(self):
        """Обновление направления движения змейки."""
        if self.next_direction:
            # Предотвращаем движение в противоположном направлении
            opposite_x = self.direction[0] * -1
            opposite_y = self.direction[1] * -1
            
            if (self.next_direction[0] != opposite_x or 
                    self.next_direction[1] != opposite_y):
                self.direction = self.next_direction
            self.next_direction = None
    
    def move(self):
        """Движение змейки."""
        # Получаем текущую позицию головы
        head_x, head_y = self.positions[0]
        
        # Вычисляем новую позицию головы
        new_x = head_x + (self.direction[0] * 20)
        new_y = head_y + (self.direction[1] * 20)
        
        # Телепортация через границы
        if new_x >= 640:
            new_x = 0
        elif new_x < 0:
            new_x = 620
        if new_y >= 480:
            new_y = 0
        elif new_y < 0:
            new_y = 460
        
        # Добавляем новую голову
        new_head = (new_x, new_y)
        self.positions.insert(0, new_head)
        
        # Удаляем хвост, если змейка не выросла
        if len(self.positions) > self.length:
            self.positions.pop()
    
    def get_head_position(self):
        """
        Возвращает позицию головы змейки.
        
        Returns:
            tuple: координаты головы (x, y)
        """
        return self.positions[0]
    
    def reset(self):
        """Сброс змейки в начальное состояние."""
        self.length = 1
        self.positions = [(320, 240)]
        self.direction = (1, 0)
        self.next_direction = None
    
    def draw(self, surface):
        """
        Отрисовка змейки на поверхности.
        
        Args:
            surface: поверхность для отрисовки
        """
        for position in self.positions:
            rect = pygame.Rect(position[0], position[1], 20, 20)
            pygame.draw.rect(surface, self.body_color, rect)
            pygame.draw.rect(surface, (0, 200, 0), rect, 1)  # Обводка

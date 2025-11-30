import pygame
import random
from game_object import GameObject


class Apple(GameObject):
    """
    Класс, представляющий яблоко в игре.
    """
    
    def __init__(self):
        """Инициализация яблока."""
        super().__init__(body_color=(255, 0, 0))
        self.randomize_position()
    
    def randomize_position(self):
        """Установка случайной позиции для яблока."""
        # Генерация координат, кратных размеру ячейки (20)
        x = random.randint(0, 31) * 20  # 32 ячейки по горизонтали
        y = random.randint(0, 23) * 20  # 24 ячейки по вертикали
        self.position = (x, y)
    
    def draw(self, surface):
        """
        Отрисовка яблока на поверхности.
        
        Args:
            surface: поверхность для отрисовки
        """
        rect = pygame.Rect(self.position[0], self.position[1], 20, 20)
        pygame.draw.rect(surface, self.body_color, rect)
        # Добавляем маленький черешок для реалистичности
        stem_rect = pygame.Rect(self.position[0] + 8, 
                               self.position[1] - 3, 4, 4)
        pygame.draw.rect(surface, (139, 69, 19), stem_rect)

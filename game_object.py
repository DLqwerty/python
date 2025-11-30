class GameObject:
    """
    Базовый класс для всех игровых объектов.
    """
    
    def __init__(self, position=None, body_color=None):
        """
        Инициализация игрового объекта.
        
        Args:
            position: начальная позиция объекта
            body_color: цвет объекта
        """
        self.position = position
        self.body_color = body_color
    
    def draw(self, surface):
        """
        Абстрактный метод для отрисовки объекта.
        
        Args:
            surface: поверхность для отрисовки
        """
        pass
    
    def update(self):
        """Обновление состояния объекта."""
        pass

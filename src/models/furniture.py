"""
Модуль для работы с моделью Мебели
Здесь описывается структура данных для предметов мебели
"""

class Furniture:
    """
    Класс, представляющий предмет мебели в системе
    """
    
    def __init__(self, id, name, category, price, material, dimensions, in_stock=True):
        """
        Конструктор класса Мебель
        
        Args:
            id (str): Уникальный идентификатор мебели
            name (str): Название мебели
            category (str): Категория (например, "Стул", "Стол", "Шкаф")
            price (float): Цена мебели в рублях
            material (str): Материал изготовления
            dimensions (str): Габариты (например, "120x80x40 см")
            in_stock (bool): Наличие на складе (по умолчанию True)
        """
        self.id = id
        self.name = name
        self.category = category
        self.price = price
        self.material = material
        self.dimensions = dimensions
        self.in_stock = in_stock

    def to_dict(self):
        """
        Преобразует объект мебели в словарь для сохранения в JSON
        
        Returns:
            dict: Словарь с данными мебели
        """
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'price': self.price,
            'material': self.material,
            'dimensions': self.dimensions,
            'in_stock': self.in_stock
        }

    @staticmethod
    def from_dict(data):
        """
        Создает объект мебели из словаря
        
        Args:
            data (dict): Словарь с данными мебели
            
        Returns:
            Furniture: Объект класса Furniture
        """
        return Furniture(
            data['id'],
            data['name'],
            data['category'],
            data['price'],
            data['material'],
            data['dimensions'],
            data.get('in_stock', True)  # Если ключа нет, используем True по умолчанию
        )

    def __str__(self):
        """
        Возвращает строковое представление объекта
        """
        status = "В наличии" if self.in_stock else "Нет в наличии"
        return f"{self.name} ({self.category}) - {self.price} руб. [{status}]"

    def __repr__(self):
        """
        Возвращает представление объекта для разработчика
        """
        return f"Furniture(id='{self.id}', name='{self.name}', category='{self.category}')"

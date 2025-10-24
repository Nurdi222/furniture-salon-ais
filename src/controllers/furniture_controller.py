"""
Модуль-контроллер для управления данными о мебели
Содержит бизнес-логику работы с каталогом мебели
"""

import json
import os

# Получаем абсолютный путь к папке проекта
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(current_dir))

# Абсолютный путь к файлу с данными о мебели
DATA_FILE = os.path.join(project_root, "furniture_data.json")


def load_furniture():
    """
    Загружает список всей мебели из JSON файла
    
    Returns:
        list: Список объектов Furniture
    """
    from src.models.furniture import Furniture
    
    # Если файл не существует, возвращаем пустой список
    if not os.path.exists(DATA_FILE):
        return []
    
    try:
        # Открываем файл для чтения
        with open(DATA_FILE, 'r', encoding='utf-8') as file:
            # Загружаем данные из JSON
            data = json.load(file)
            # Преобразуем словари в объекты Furniture
            furniture_list = [Furniture.from_dict(item) for item in data]
            return furniture_list
    except (FileNotFoundError, json.JSONDecodeError, KeyError) as e:
        # Если возникла ошибка (файл не найден, неверный формат и т.д.)
        print(f"⚠️ Предупреждение: Ошибка при загрузке данных: {e}")
        return []
    except Exception as e:
        print(f"⚠️ Предупреждение: Неожиданная ошибка при загрузке: {e}")
        return []


def save_furniture(furniture_list):
    """
    Сохраняет список мебели в JSON файл
    
    Args:
        furniture_list (list): Список объектов Furniture для сохранения
    """
    from src.models.furniture import Furniture
    
    try:
        # Преобразуем объекты в словари
        json_data = [item.to_dict() for item in furniture_list]
        
        # Сохраняем в файл с красивым форматированием
        with open(DATA_FILE, 'w', encoding='utf-8') as file:
            json.dump(json_data, file, ensure_ascii=False, indent=4)
        
        print(f"✅ Данные успешно сохранены в файл: {DATA_FILE}")
        return True
    except Exception as e:
        print(f"❌ Ошибка при сохранении данных: {e}")
        return False


def get_all_furniture():
    """
    Возвращает весь каталог мебели
    
    Returns:
        list: Список всех объектов Furniture
    """
    return load_furniture()


def add_furniture(new_furniture):
    """
    Добавляет новый предмет мебели в каталог
    
    Args:
        new_furniture (Furniture): Новый объект мебели для добавления
        
    Returns:
        bool: True если добавление успешно, False если ошибка
    """
    # Загружаем текущий каталог
    furniture_list = load_furniture()
    
    # Проверяем, нет ли уже мебели с таким ID
    for item in furniture_list:
        if item.id == new_furniture.id:
            raise ValueError(f"Мебель с ID '{new_furniture.id}' уже существует в каталоге.")
    
    # Добавляем новую мебель
    furniture_list.append(new_furniture)
    
    # Сохраняем обновленный каталог и возвращаем результат
    success = save_furniture(furniture_list)
    if success:
        print(f"✅ Новая мебель '{new_furniture.name}' успешно добавлена в каталог!")
    return success


def find_furniture_by_id(furniture_id):
    """
    Находит мебель по её ID
    
    Args:
        furniture_id (str): ID мебели для поиска
        
    Returns:
        Furniture or None: Найденный объект мебели или None если не найден
    """
    furniture_list = load_furniture()
    
    # Ищем мебель с указанным ID
    for item in furniture_list:
        if item.id == furniture_id:
            return item
    
    # Если не нашли, возвращаем None
    return None


def delete_furniture_by_id(furniture_id):
    """
    Удаляет мебель из каталога по ID
    
    Args:
        furniture_id (str): ID мебели для удаления
        
    Returns:
        bool: True если удаление успешно, False если мебель не найдена
    """
    furniture_list = load_furniture()
    
    # Ищем индекс мебели с указанным ID
    for i, item in enumerate(furniture_list):
        if item.id == furniture_id:
            # Удаляем мебель по индексу
            del furniture_list[i]
            # Сохраняем обновленный каталог
            save_furniture(furniture_list)
            return True
    
    return False


def update_furniture_stock(furniture_id, in_stock):
    """
    Обновляет статус наличия мебели
    
    Args:
        furniture_id (str): ID мебели
        in_stock (bool): Новый статус наличия
        
    Returns:
        bool: True если обновление успешно, False если мебель не найдена
    """
    furniture_list = load_furniture()
    
    # Ищем мебель с указанным ID
    for item in furniture_list:
        if item.id == furniture_id:
            # Обновляем статус
            item.in_stock = in_stock
            # Сохраняем изменения
            save_furniture(furniture_list)
            return True
    
    return False

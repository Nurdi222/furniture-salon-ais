#!/usr/bin/env python3
"""
ГЛАВНЫЙ МОДУЛЬ АВТОМАТИЗИРОВАННОЙ ИНФОРМАЦИОННОЙ СИСТЕМЫ
Салон по производству мебели

Этот файл является точкой входа в программу.
Здесь находится основной цикл работы приложения.
"""

# Импортируем необходимые модули
from src.views.main_menu import (
    show_main_menu, 
    show_furniture_list, 
    show_furniture_item,
    get_new_furniture_data,
    show_success_message,
    show_error_message,
    press_enter_to_continue
)
from src.controllers.furniture_controller import (
    get_all_furniture,
    add_furniture,
    find_furniture_by_id
)
from src.models.furniture import Furniture


def main():
    """
    Основная функция программы
    Управляет главным циклом работы приложения
    """
    print("🚀 Запуск Автоматизированной Информационной Системы...")
    print("📦 Инициализация каталога мебели...")
    
    # Загружаем данные о мебели при старте
    furniture_list = get_all_furniture()
    
    show_success_message(f"Система готова к работе! Загружено {len(furniture_list)} предметов мебели.")
    press_enter_to_continue()
    
    # Главный цикл программы
    while True:
        try:
            # Показываем главное меню и получаем выбор пользователя
            user_choice = show_main_menu()
            
            # Обрабатываем выбор пользователя
            if user_choice == '1':
                # Показать весь каталог мебели
                show_furniture_list(furniture_list)
                press_enter_to_continue()
                
            elif user_choice == '2':
                # Добавить новую мебель
                try:
                    # Получаем данные от пользователя
                    id, name, category, price, material, dimensions = get_new_furniture_data()
                    
                    # Создаем новый объект мебели
                    new_furniture_item = Furniture(id, name, category, price, material, dimensions)
                    
                    # Добавляем мебель в каталог
                    add_furniture(new_furniture_item)
                    
                    show_success_message(f"Новая мебель '{name}' успешно добавлена в каталог!")
                    
                    # Обновляем список после добавления
                    furniture_list = get_all_furniture()
                    
                except ValueError as e:
                    show_error_message(str(e))
                except Exception as e:
                    show_error_message(f"Произошла непредвиденная ошибка: {e}")
                
                press_enter_to_continue()
                
            elif user_choice == '3':
                # Найти мебель по ID
                search_id = input("\n🔍 Введите ID мебели для поиска: ").strip()
                
                if search_id:
                    found_item = find_furniture_by_id(search_id)
                    show_furniture_item(found_item)
                else:
                    show_error_message("ID не может быть пустым.")
                
                press_enter_to_continue()
                
            elif user_choice == '4':
                # Выход из программы
                print("\n" + "="*50)
                print("👋 ДО СВИДАНИЯ!")
                print("Благодарим за использование нашей системы.")
                print("="*50)
                break
                
            else:
                # Неверный ввод
                show_error_message("Неверный пункт меню. Пожалуйста, выберите число от 1 до 4.")
                press_enter_to_continue()
                
        except KeyboardInterrupt:
            # Обработка прерывания программы (Ctrl+C)
            print("\n\n⚠️ Программа прервана пользователем.")
            break
        except Exception as e:
            # Обработка любых других ошибок
            show_error_message(f"Произошла критическая ошибка: {e}")
            press_enter_to_continue()


# Проверяем, запущен ли файл напрямую
if __name__ == "__main__":
    """
    Этот блок выполняется только если файл запущен напрямую,
    а не импортирован как модуль в другой файл
    """
    main()

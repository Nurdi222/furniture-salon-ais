"""
Модуль для отображения пользовательского интерфейса
Здесь находятся все функции для вывода информации на экран
"""

def show_main_menu():
    """
    Показывает главное меню системы и возвращает выбор пользователя
    
    Returns:
        str: Выбор пользователя (1, 2, 3 или 4)
    """
    print("\n" + "="*50)
    print("    АВТОМАТИЗИРОВАННАЯ ИНФОРМАЦИОННАЯ СИСТЕМА")
    print("           САЛОН ПРОИЗВОДСТВА МЕБЕЛИ")
    print("="*50)
    print("1. 📋 Показать весь каталог мебели")
    print("2. ➕ Добавить новую мебель в каталог")
    print("3. 🔍 Найти мебель по ID")
    print("4. 🚪 Выход из программы")
    print("-"*50)
    
    choice = input("Введите номер выбранного пункта меню (1-4): ")
    return choice.strip()


def show_furniture_list(furniture_list):
    """
    Показывает список всей мебели в виде таблицы
    
    Args:
        furniture_list (list): Список объектов Furniture
    """
    if not furniture_list:
        print("\n❌ В каталоге пока нет мебели.")
        return
    
    print("\n" + "="*80)
    print("📋 КАТАЛОГ МЕБЕЛИ")
    print("="*80)
    print(f"{'ID':<8} {'Название':<20} {'Категория':<12} {'Цена':<10} {'Материал':<15} {'Наличие':<12}")
    print("-"*80)
    
    for item in furniture_list:
        status = "✅ В наличии" if item.in_stock else "❌ Нет в наличии"
        print(f"{item.id:<8} {item.name:<20} {item.category:<12} {item.price:<10} {item.material:<15} {status:<12}")
    
    print("="*80)
    print(f"Всего предметов в каталоге: {len(furniture_list)}")


def show_furniture_item(item):
    """
    Показывает подробную информацию об одном предмете мебели
    
    Args:
        item (Furniture or None): Объект мебели или None если не найден
    """
    if item:
        print("\n" + "="*50)
        print("🔍 ПОДРОБНАЯ ИНФОРМАЦИЯ О МЕБЕЛИ")
        print("="*50)
        print(f"🆔 ID: {item.id}")
        print(f"📝 Название: {item.name}")
        print(f"📂 Категория: {item.category}")
        print(f"💰 Цена: {item.price} руб.")
        print(f"🌳 Материал: {item.material}")
        print(f"📏 Габариты: {item.dimensions}")
        status = "✅ В наличии" if item.in_stock else "❌ Нет в наличии"
        print(f"📦 Статус: {status}")
        print("="*50)
    else:
        print("\n❌ Мебель с указанным ID не найдена в каталоге.")


def get_new_furniture_data():
    """
    Запрашивает у пользователя данные для новой мебели
    
    Returns:
        tuple: Кортеж с данными (id, name, category, price, material, dimensions)
    """
    print("\n" + "="*50)
    print("➕ ДОБАВЛЕНИЕ НОВОЙ МЕБЕЛИ В КАТАЛОГ")
    print("="*50)
    
    print("Пожалуйста, введите данные о новой мебели:")
    id = input("🆔 Введите уникальный ID мебели: ").strip()
    name = input("📝 Введите название мебели: ").strip()
    category = input("📂 Введите категорию (например, 'Стул', 'Стол', 'Шкаф'): ").strip()
    
    # Проверяем корректность ввода цены
    while True:
        try:
            price = float(input("💰 Введите цену в рублях: ").strip())
            if price < 0:
                print("❌ Цена не может быть отрицательной. Попробуйте снова.")
                continue
            break
        except ValueError:
            print("❌ Неверный формат цены. Введите число (например: 1500.50).")
    
    material = input("🌳 Введите материал изготовления: ").strip()
    dimensions = input("📏 Введите габариты (например: '120x80x40 см'): ").strip()
    
    return id, name, category, price, material, dimensions


def show_success_message(message):
    """
    Показывает сообщение об успешном выполнении операции
    
    Args:
        message (str): Текст сообщения
    """
    print(f"\n✅ {message}")


def show_error_message(message):
    """
    Показывает сообщение об ошибке
    
    Args:
        message (str): Текст сообщения
    """
    print(f"\n❌ {message}")


def press_enter_to_continue():
    """
    Ждет, пока пользователь нажмет Enter для продолжения
    """
    input("\nНажмите Enter для продолжения...")

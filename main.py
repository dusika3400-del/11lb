from menu import MainMenu

def main():
    """
    Основная функция программы
    """
    print("="*50)
    print("ПРОГРАММА: Обработка массива точек")
    print("Задание: К каждой точке прибавить ближайшую точку")
    print("="*50)
    
    # Создаем и запускаем меню
    menu = MainMenu()
    menu.run()


# Запуск программы
if __name__ == "__main__":
    main()
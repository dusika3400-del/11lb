from utils import find_nearest_point, calculate_distance

class Task7:
    def __init__(self):
        self.points = []  # Входные данные
        self.result = []  # Результат
    
    def set_points(self, points):
        """
        Устанавливает точки и сбрасывает результат
        """
        self.points = points
        self.result = []  # Сбрасываем результат при новых данных
        print(f"\nЗадано {len(points)} точек")
    
    def execute(self):
        """
        Выполняет алгоритм задания №7
        """
        if not self.points:
            print("Ошибка: сначала введите точки!")
            return False
        
        if len(self.points) < 2:
            print("Ошибка: нужно минимум 2 точки!")
            return False
        
        print("\nВыполняю алгоритм...")
        
        # Для каждой точки находим ближайшую и складываем их
        self.result = []
        for point in self.points:
            nearest = find_nearest_point(point, self.points)
            if nearest:
                # Складываем координаты
                new_x = point[0] + nearest[0]
                new_y = point[1] + nearest[1]
                self.result.append((new_x, new_y))
            else:
                # Если нет ближайшей (только одна точка), оставляем как есть
                self.result.append(point)
        
        print("Алгоритм выполнен успешно!")
        return True
    
    def show_result(self):
        """
        Выводит результат
        """
        if not self.result:
            print("Результат пуст. Сначала выполните алгоритм!")
            return
        
        print("\n" + "="*50)
        print("РЕЗУЛЬТАТ:")
        print("="*50)
        
        for i, (original, new_point) in enumerate(zip(self.points, self.result)):
            # Находим ближайшую точку для вывода информации
            nearest = find_nearest_point(original, self.points)
            if nearest:
                distance = calculate_distance(original, nearest)
                print(f"{i+1}. Исходная точка: {original}")
                print(f"   Ближайшая точка: {nearest} (расстояние: {distance:.2f})")
                print(f"   Результат сложения: {new_point}")
                print("-" * 40)
    
    def run_menu(self):
        """
        Меню для задания №7
        """
        from utils import generate_random_points, input_points_manually
        
        while True:
            print("\n" + "="*50)
            print("ЗАДАНИЕ 7: Сложение точек с ближайшими")
            print("="*50)
            print("1. Ввести точки вручную")
            print("2. Сгенерировать случайные точки")
            print("3. Показать текущие точки")
            print("4. Выполнить алгоритм")
            print("5. Показать результат")
            print("6. Вернуться в главное меню")
            
            choice = input("\nВыберите действие (1-6): ").strip()
            
            if choice == "1":
                points = input_points_manually()
                self.set_points(points)
            
            elif choice == "2":
                try:
                    count = int(input("Сколько точек сгенерировать? (по умолчанию 5): ") or "5")
                    points = generate_random_points(count)
                    self.set_points(points)
                except ValueError:
                    print("Ошибка: введите число!")
            
            
            elif choice == "3":
                if self.points:
                    print(f"\nТекущие точки ({len(self.points)}):")
                    for i, point in enumerate(self.points, 1):
                        print(f"{i}. {point}")
                else:
                    print("\nТочки не заданы")
            
            elif choice == "4":
                success = self.execute()
                if success:
                    input("\nНажмите Enter для продолжения...")
            
            elif choice == "5":
                self.show_result()
                input("\nНажмите Enter для продолжения...")
            
            elif choice == "6":
                print("Возвращаемся в главное меню...")
                break
            
            else:
                print("Ошибка: выберите от 1 до 6")
import random
import math

def generate_random_points(count=5, min_val=-10, max_val=10):
    """
    Генерирует случайные точки
    """
    points = []
    for _ in range(count):
        x = random.randint(min_val, max_val)
        y = random.randint(min_val, max_val)
        points.append((x, y))
    return points

def input_points_manually():
    """
    Позволяет пользователю ввести точки вручную
    """
    points = []
    print("\nВведите точки в формате: x,y (например: 1,2)")
    print("Для завершения ввода введите 'stop'")
    
    while True:
        user_input = input("Точка: ").strip()
        if user_input.lower() == 'stop':
            break
        
        try:
            # Разделяем ввод по запятой
            coords = user_input.split(',')
            if len(coords) != 2:
                print("Ошибка: введите две координаты через запятую")
                continue
            
            x = float(coords[0].strip())
            y = float(coords[1].strip())
            points.append((x, y))
            print(f"Добавлена точка: ({x}, {y})")
            
        except ValueError:
            print("Ошибка: введите числа через запятую")
    
    return points

def calculate_distance(point1, point2):
    """
    Вычисляет расстояние между двумя точками
    """
    x1, y1 = point1
    x2, y2 = point2
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def find_nearest_point(target_point, all_points):
    
    """
    Находит ближайшую точку к заданной (кроме самой себя)
    """
    if len(all_points) <= 1:
        return None
    
    # Исключаем саму точку из поиска
    other_points = [p for p in all_points if p != target_point]
    if not other_points:
        return None
    
    # Находим ближайшую точку
    nearest = min(other_points, key=lambda p: calculate_distance(target_point, p))
    return nearest
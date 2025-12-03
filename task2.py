import sys


def calculate_ellipse_relation(center_x, center_y, radius_x, radius_y, point_x, point_y):
    """
    Определяет положение точки относительно эллипса.
    Возвращает:
    0 - точка на эллипсе
    1 - точка внутри эллипса
    2 - точка снаружи эллипса
    """
    # Смещаем точку относительно центра эллипса
    dx = point_x - center_x
    dy = point_y - center_y

    # Вычисляем значение уравнения эллипса (dx²/a² + dy²/b²)
    value = (dx * dx) / (radius_x * radius_x) + (dy * dy) / (radius_y * radius_y)

    # Определяем положение точки с учётом погрешности вычислений
    epsilon = 1e-10  # Маленькое число для учёта погрешности при сравнении

    if abs(value - 1.0) < epsilon:
        return 0  # На эллипсе
    elif value < 1.0:
        return 1  # Внутри эллипса
    else:
        return 2  # Снаружи эллипса


def main():
    # Проверяем, что передано два аргумента (пути к файлам)
    if len(sys.argv) != 3:
        print("Использование: python program.py <файл_эллипса> <файл_точек>")
        sys.exit(1)

    ellipse_file = sys.argv[1]
    points_file = sys.argv[2]

    try:
        # Читаем параметры эллипса из первого файла
        with open(ellipse_file, 'r') as f:
            lines = f.readlines()

        # Парсим координаты центра и радиусы
        # Учитываем, что файл может содержать пустые строки
        ellipse_data = []
        for line in lines:
            line = line.strip()
            if line:  # Пропускаем пустые строки
                parts = line.split()
                for part in parts:
                    ellipse_data.append(float(part))

        if len(ellipse_data) < 4:
            print("Ошибка: файл эллипса должен содержать минимум 4 числа (x_center y_center radius_x radius_y)")
            sys.exit(1)

        center_x, center_y = ellipse_data[0], ellipse_data[1]
        radius_x, radius_y = ellipse_data[2], ellipse_data[3]

        # Проверяем корректность радиусов
        if radius_x <= 0 or radius_y <= 0:
            print("Ошибка: радиусы эллипса должны быть положительными числами")
            sys.exit(1)

        # Читаем координаты точек из второго файла
        points = []
        with open(points_file, 'r') as f:
            lines = f.readlines()

        for line in lines:
            line = line.strip()
            if line:  # Пропускаем пустые строки
                parts = line.split()
                if len(parts) >= 2:
                    x = float(parts[0])
                    y = float(parts[1])
                    points.append((x, y))

        if not points:
            print("Ошибка: файл точек не содержит координат")
            sys.exit(1)

        if len(points) > 100:
            print("Ошибка: количество точек превышает 100")
            sys.exit(1)

        # Для каждой точки определяем положение относительно эллипса
        for point in points:
            result = calculate_ellipse_relation(center_x, center_y, radius_x, radius_y, point[0], point[1])
            print(result)

    except FileNotFoundError as e:
        print(f"Ошибка: файл не найден - {e.filename}")
        sys.exit(1)
    except ValueError as e:
        print(f"Ошибка: неверный формат числа в файле")
        sys.exit(1)
    except Exception as e:
        print(f"Ошибка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
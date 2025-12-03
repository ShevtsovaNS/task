import sys


def generate_path(n, m):
    """Генерирует путь для одного массива с параметрами n и m."""
    path = []
    current = 1  # Начинаем с первого элемента

    while True:
        path.append(current)
        # Вычисляем последний элемент интервала длины m, начиная с current
        # (current + m - 1) даёт последний элемент, но нужно учесть круговой характер
        # Если результат больше n, возвращаемся к началу
        end = (current + m - 1) % n
        if end == 0:
            end = n
        # Начало следующего интервала - конец текущего
        current = end
        # Если вернулись к первому элементу - заканчиваем
        if current == 1:
            break

    return path


def main():
    # Проверяем количество аргументов
    if len(sys.argv) != 5:
        print("Использование: python script.py n1 m1 n2 m2")
        print("Пример: python script.py 6 3 5 4")
        return

    # Парсим аргументы
    try:
        n1 = int(sys.argv[1])
        m1 = int(sys.argv[2])
        n2 = int(sys.argv[3])
        m2 = int(sys.argv[4])
    except ValueError:
        print("Ошибка: все аргументы должны быть целыми числами")
        return

    # Проверяем корректность входных данных
    if n1 < 1 or n2 < 1 or m1 < 1 or m2 < 1:
        print("Ошибка: все параметры должны быть положительными числами")
        return

    # Генерируем пути для обоих массивов
    path1 = generate_path(n1, m1)
    path2 = generate_path(n2, m2)

    # Объединяем пути и выводим результат
    result = ''.join(map(str, path1)) + ''.join(map(str, path2))
    print(result)


if __name__ == "__main__":
    main()
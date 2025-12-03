import sys


def min_moves_to_same(nums, max_moves=20):
    # Сортируем массив
    nums.sort()
    n = len(nums)

    # Если массив пуст, то 0 ходов
    if n == 0:
        return 0

    # Находим медиану (для нечетного количества) или любое из двух средних чисел
    median = nums[n // 2]

    # Вычисляем количество ходов для приведения всех чисел к медиане
    moves = 0
    for num in nums:
        moves += abs(num - median)

    return moves


def main():
    # Проверяем наличие аргумента командной строки
    if len(sys.argv) < 2:
        print("Ошибка: необходимо указать имя файла в качестве аргумента.")
        print("Использование: python program.py <имя_файла>")
        return

    filename = sys.argv[1]

    try:
        # Читаем числа из файла
        with open(filename, 'r') as file:
            nums = []
            for line in file:
                line = line.strip()
                if line:  # Пропускаем пустые строки
                    nums.append(int(line))

        # Вычисляем минимальное количество ходов
        moves = min_moves_to_same(nums)

        # Проверяем ограничение по количеству ходов
        if moves <= 20:
            print(moves)
        else:
            print("20 ходов недостаточно для приведения всех элементов массива к одному числу.")

    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден.")
    except ValueError:
        print("Ошибка: файл должен содержать только целые числа.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()
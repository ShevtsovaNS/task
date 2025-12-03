import json
import sys


def load_json_file(filepath):
    """Загружает JSON из файла"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Ошибка: Файл {filepath} не найден")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Ошибка: Файл {filepath} содержит некорректный JSON")
        sys.exit(1)


def save_json_file(filepath, data):
    """Сохраняет данные в JSON файл"""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Ошибка при сохранении файла {filepath}: {e}")
        sys.exit(1)


def fill_values(test_structure, values_dict):
    """Рекурсивно заполняет поля value в структуре тестов"""
    if isinstance(test_structure, dict):
        # Если у элемента есть id, проверяем есть ли для него значение
        if 'id' in test_structure:
            test_id = test_structure['id']
            if str(test_id) in values_dict:
                test_structure['value'] = values_dict[str(test_id)]
            elif test_id in values_dict:
                test_structure['value'] = values_dict[test_id]

        # Рекурсивно обрабатываем вложенные структуры
        for key in test_structure:
            if isinstance(test_structure[key], (dict, list)):
                fill_values(test_structure[key], values_dict)

    elif isinstance(test_structure, list):
        for item in test_structure:
            fill_values(item, values_dict)


def create_values_dict(values_data):
    """Создает словарь значений из данных values.json"""
    values_dict = {}
    if 'values' in values_data:
        for item in values_data['values']:
            values_dict[str(item['id'])] = item['value']
    return values_dict


def main():
    # Проверяем количество аргументов
    if len(sys.argv) != 4:
        print("Использование: python program.py <values.json> <tests.json> <report.json>")
        print("Пример: python program.py values.json tests.json report.json")
        sys.exit(1)

    # Получаем пути к файлам из аргументов командной строки
    values_path = sys.argv[1]
    tests_path = sys.argv[2]
    report_path = sys.argv[3]

    # Загружаем данные из файлов
    values_data = load_json_file(values_path)
    tests_data = load_json_file(tests_path)

    # Создаем словарь значений для быстрого поиска
    values_dict = create_values_dict(values_data)

    # Создаем копию структуры tests, чтобы не изменять оригинал
    report_data = json.loads(json.dumps(tests_data))

    # Заполняем значения в структуре отчета
    fill_values(report_data, values_dict)

    # Сохраняем результат в report.json
    save_json_file(report_path, report_data)

    print(f"Отчет успешно сохранен в {report_path}")


if __name__ == "__main__":
    main()
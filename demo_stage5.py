#!/usr/bin/env python3
"""
Демонстрационные скрипты для Этапа 5 - Дополнительные команды
"""

import os
import json


def create_test_vfs():
    """Создает тестовую VFS для этапа 5"""
    vfs_content = {
        "home": {
            "user": {
                "documents": {
                    "file1.txt": "строка1\nстрока2\nстрока2\nстрока3",
                    "file2.txt": "уникальная\nдругая\nтретья"
                }
            }
        }
    }

    with open('stage5_vfs.json', 'w', encoding='utf-8') as f:
        json.dump(vfs_content, f, ensure_ascii=False, indent=2)
    print("Создан: stage5_vfs.json")


def create_test_scripts():
    """Создает тестовые скрипты"""
    scripts = {
        'stage5_test_script.txt': """# Тестовый скрипт для Этапа 5 - Дополнительные команды
help

# Начинаем с чистой VFS
vfs-info
ls

# Создаем структуру директорий
mkdir projects
mkdir projects/python
mkdir projects/cpp
mkdir documents

ls

# Создаем файлы
touch file1.txt
touch projects/python/main.py
touch projects/cpp/app.cpp
touch documents/report.doc

ls
ls projects
ls projects/python

# Тестируем удаление
rmdir empty_dir  # Должна быть ошибка - нет такой директории

# Создаем пустую директорию и удаляем ее
mkdir temp_dir
ls
rmdir temp_dir
ls

# Пытаемся удалить непустую директорию
rmdir projects  # Должна быть ошибка - директория не пуста

# Сохраняем нашу созданную VFS
vfs-save created_vfs.json
vfs-info

exit
"""
    }

    for filename, content in scripts.items():
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Создан: {filename}")


def test_creation_commands():
    """Тест команд создания"""
    print("=== Тестирование команд создания ===")
    os.system('python3 emulator.py --startup_script stage5_test_script.txt')


def test_with_existing_vfs():
    """Тест с существующей VFS"""
    print("\n=== Тестирование с существующей VFS ===")
    os.system('python3 emulator.py --vfs_path stage5_vfs.json --startup_script stage5_test_script.txt')


def test_interactive():
    """Интерактивный тест"""
    print("\n=== Интерактивный режим ===")
    print("Теперь можно тестировать все команды вручную:")
    os.system('python3 emulator.py --vfs_path stage5_vfs.json')


if __name__ == "__main__":
    print("=== Демонстрация Этапа 5: Дополнительные команды ===")

    # Создаем тестовые файлы
    create_test_vfs()
    create_test_scripts()

    print("\nВыберите сценарий тестирования:")
    print("1 - Создание структуры с нуля")
    print("2 - Работа с существующей VFS")
    print("3 - Интерактивный режим")
    print("4 - Все тесты")

    choice = input("Введите выбор (1-4): ").strip()

    if choice == "1":
        test_creation_commands()
    elif choice == "2":
        test_with_existing_vfs()
    elif choice == "3":
        test_interactive()
    elif choice == "4":
        test_creation_commands()
        test_with_existing_vfs()
        test_interactive()
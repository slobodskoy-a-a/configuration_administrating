#!/usr/bin/env python3
"""
Демонстрационные скрипты для Этапа 3 - Тестирование VFS
"""

import os
import json


def create_test_vfs_files():
    """Создает тестовые VFS файлы"""
    vfs_files = {
        'simple_vfs.json': {
            "home": {
                "user": {
                    "documents": {
                        "file1.txt": "Содержимое файла 1",
                        "file2.txt": "Содержимое файла 2"
                    },
                    "downloads": {
                        "image.png": "base64:c29tZSBiaW5hcnkgZGF0YQ=="
                    }
                }
            },
            "etc": {
                "config.txt": "Конфигурационные настройки",
                "system.conf": "Системные настройки"
            },
            "var": {
                "log": {
                    "system.log": "Логи системы",
                    "app.log": "Логи приложения"
                }
            }
        },
        'deep_vfs.json': {
            "level1": {
                "file1.txt": "Файл на уровне 1",
                "level2": {
                    "file2.txt": "Файл на уровне 2",
                    "level3": {
                        "file3.txt": "Файл на уровне 3",
                        "deep_file.txt": "Глубокий файл"
                    }
                }
            }
        }
    }

    for filename, content in vfs_files.items():
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(content, f, ensure_ascii=False, indent=2)
        print(f"Создан: {filename}")


def test_simple_vfs():
    """Тест с простой VFS"""
    print("=== Тестирование с простой VFS ===")
    os.system('python3 emulator.py --vfs_path simple_vfs.json --startup_script vfs_test_script.txt')


def test_deep_vfs():
    """Тест с глубокой VFS"""
    print("\n=== Тестирование с глубокой VFS ===")
    os.system('python3 emulator.py --vfs_path deep_vfs.json --startup_script vfs_test_script.txt')


def test_vfs_commands():
    """Тест VFS команд"""
    print("\n=== Тестирование VFS команд ===")
    os.system('python3 emulator.py --vfs_path simple_vfs.json --startup_script vfs_commands_test.txt')


def create_test_scripts():
    """Создает тестовые скрипты для VFS"""
    scripts = {
        'vfs_test_script.txt': """# Тестовый скрипт для VFS
vfs-info
ls
vfs-save backup_vfs.json
vfs-info
exit
""",
        'vfs_commands_test.txt': """# Тест команд VFS
vfs-info
ls
vfs-save my_backup.json
exit
"""
    }

    for filename, content in scripts.items():
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Создан: {filename}")


if __name__ == "__main__":
    print("=== Демонстрация Этапа 3: VFS ===")

    # Создаем тестовые VFS файлы и скрипты
    create_test_vfs_files()
    create_test_scripts()

    print("\nВыберите сценарий тестирования:")
    print("1 - Простая VFS")
    print("2 - Глубокая VFS")
    print("3 - Тест VFS команд")
    print("4 - Все тесты")

    choice = input("Введите выбор (1-4): ").strip()

    if choice == "1":
        test_simple_vfs()
    elif choice == "2":
        test_deep_vfs()
    elif choice == "3":
        test_vfs_commands()
    elif choice == "4":
        test_simple_vfs()
        test_deep_vfs()
        test_vfs_commands()
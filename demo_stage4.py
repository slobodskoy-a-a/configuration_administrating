#!/usr/bin/env python3
"""
Демонстрационные скрипты для Этапа 4 - Основные команды
"""

import os
import json


def create_test_vfs():
    """Создает тестовую VFS для этапа 4"""
    vfs_content = {
        "home": {
            "user": {
                "documents": {
                    "file1.txt": "строка1\nстрока2\nстрока2\nстрока3\nстрока3\nстрока3",
                    "file2.txt": "уникальная\nуникальная\nдругая\nдругая\nтретья",
                    "report.pdf": "base64:c29tZSBiaW5hcnkgZGF0YQ=="
                },
                "downloads": {
                    "image.png": "base64:c29tZSBiaW5hcnkgZGF0YQ==",
                    "archive.zip": "base64:c29tZSBiaW5hcnkgZGF0YQ=="
                }
            }
        },
        "etc": {
            "config.txt": "настройка1\nнастройка2\nнастройка1",
            "system.conf": "системные настройки"
        },
        "var": {
            "log": {
                "system.log": "лог1\nлог1\nлог2\nлог3",
                "app.log": "приложение\nприложение\nошибка"
            }
        },
        "tmp": {
            "cache": {
                "temp1.tmp": "временные данные",
                "temp2.tmp": "кеш"
            }
        }
    }

    with open('advanced_vfs.json', 'w', encoding='utf-8') as f:
        json.dump(vfs_content, f, ensure_ascii=False, indent=2)
    print("Создан: advanced_vfs.json")


def create_test_scripts():
    """Создает тестовые скрипты"""
    scripts = {
        'stage4_test_script.txt': """# Тестовый скрипт для Этапа 4 - Основные команды
vfs-info
pwd

# Тестируем ls
ls
ls /home

# Тестируем cd
cd home
pwd
ls

cd user/documents
pwd
ls

cd /
pwd

# Тестируем find
find file
find .txt
find config

# Тестируем uniq
cd /home/user/documents
ls
uniq file1.txt
uniq file2.txt

# Возвращаемся и тестируем другие файлы
cd /var/log
ls
uniq system.log

cd /etc
uniq config.txt

# Сохраняем VFS
cd /
vfs-save stage4_backup.json
vfs-info

exit
"""
    }

    for filename, content in scripts.items():
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Создан: {filename}")


def test_basic_commands():
    """Тест основных команд"""
    print("=== Тестирование основных команд ===")
    os.system('python3 emulator.py --vfs_path advanced_vfs.json --startup_script stage4_test_script.txt')


def test_interactive():
    """Интерактивный тест"""
    print("\n=== Интерактивный режим ===")
    print("Теперь можно тестировать команды вручную:")
    os.system('python3 emulator.py --vfs_path advanced_vfs.json')


if __name__ == "__main__":
    print("=== Демонстрация Этапа 4: Основные команды ===")

    # Создаем тестовые файлы
    create_test_vfs()
    create_test_scripts()

    print("\nВыберите сценарий тестирования:")
    print("1 - Автоматический тест (скрипт)")
    print("2 - Интерактивный режим")
    print("3 - Оба теста")

    choice = input("Введите выбор (1-3): ").strip()

    if choice == "1":
        test_basic_commands()
    elif choice == "2":
        test_interactive()
    elif choice == "3":
        test_basic_commands()
        test_interactive()
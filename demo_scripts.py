#!/usr/bin/env python3
"""
Демонстрационные скрипты для Этапа 2 - Тестирование функций конфигурации
"""

import subprocess
import os


def test_script_1():
    """Тест с базовым скриптом"""
    print("=== Тестирование со script1 ===")
    os.system('python3 emulator.py --startup_script test_script1.txt')


def test_script_2():
    """Тест с другим скриптом"""
    print("\n=== Тестирование со script2 ===")
    os.system('python3 emulator.py --startup_script test_script2.txt')


def test_with_vfs_path():
    """Тест с параметром пути VFS"""
    print("\n=== Тестирование с путем VFS ===")
    os.system('python3 emulator.py --vfs_path ./my_vfs --startup_script test_script1.txt')


def test_no_arguments():
    """Тест без аргументов (только интерактивный режим)"""
    print("\n=== Тестирование без аргументов ===")
    print("Это запустит интерактивный режим напрямую")
    os.system('python3 emulator.py')


def create_test_scripts():
    """Создает тестовые файлы скриптов"""
    scripts = {
        'test_script1.txt': """# Тестовый скрипт 1 - Основные команды
ls
ls /home/user
cd /var/log
cd

# Эта команда вызовет ошибку, но скрипт продолжит работу
unknown_command

ls file1 file2 file3

# Финальная команда
exit
""",
        'test_script2.txt': """# Тестовый скрипт 2 - Множественные операции
ls
cd /etc
ls config.conf system.conf
cd /usr/local/bin

# Тест пустой строки


# Еще одна команда
ls -l -a

# Конец скрипта
"""
    }

    for filename, content in scripts.items():
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Создан: {filename}")


if __name__ == "__main__":
    print("=== Демонстрация Этапа 2: Конфигурация ===")

    # Создаем тестовые скрипты
    create_test_scripts()

    print("\nВыберите сценарий тестирования:")
    print("1 - Базовое выполнение скрипта")
    print("2 - Тест нескольких скриптов")
    print("3 - С параметром пути VFS")
    print("4 - Только интерактивный режим")
    print("5 - Запустить все тесты")

    choice = input("Введите выбор (1-5): ").strip()

    if choice == "1":
        test_script_1()
    elif choice == "2":
        test_script_2()
    elif choice == "3":
        test_with_vfs_path()
    elif choice == "4":
        test_no_arguments()
    elif choice == "5":
        test_script_1()
        test_script_2()
        test_with_vfs_path()
        test_no_arguments()
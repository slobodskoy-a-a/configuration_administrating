#!/usr/bin/env python3
"""
Эмулятор командной строки ОС (Вариант 20)
Этап 2: Конфигурация - делаем эмулятор настраиваемым
"""

import sys
import argparse
import os


class VFS:
    """Виртуальная файловая система (пока заглушка)"""

    def __init__(self):
        self.name = "VFS20"  # Имя VFS для приглашения


def parse_input(input_string):
    """
    Простой парсер, который разделяет ввод на команду и аргументы по пробелам
    """
    parts = input_string.strip().split()
    if not parts:
        return "", []
    return parts[0], parts[1:]


def cmd_ls(vfs, args):
    """
    Команда ls - заглушка, выводит свое имя и аргументы
    """
    if args:
        return f"ls: аргументы - {', '.join(args)}"
    else:
        return "ls: без аргументов"


def cmd_cd(vfs, args):
    """
    Команда cd - заглушка, выводит свое имя и аргументы
    """
    if args:
        return f"cd: аргументы - {', '.join(args)}"
    else:
        return "cd: без аргументов"


def cmd_exit(vfs, args):
    """
    Команда exit - завершает работу эмулятора
    """
    print("Завершение работы эмулятора")
    sys.exit(0)


def run_startup_script(script_path, vfs, prompt):
    """
    Выполняет команды из стартового скрипта
    Ошибочные строки пропускаются, выполнение продолжается
    """
    if not os.path.exists(script_path):
        print(f"Ошибка: Стартовый скрипт не найден: {script_path}")
        return

    print(f"Выполнение стартового скрипта: {script_path}")
    print("-" * 50)

    commands = {
        'ls': cmd_ls,
        'cd': cmd_cd,
        'exit': cmd_exit,
    }

    try:
        with open(script_path, 'r', encoding='utf-8') as f:
            line_number = 0
            for line in f:
                line_number += 1
                line = line.strip()

                # Пропускаем пустые строки и комментарии
                if not line or line.startswith('#'):
                    continue

                # Отображаем введенную команду (ЗДЕСЬ ИСПРАВЛЕНИЕ - БЕЗ ПРОБЕЛА)
                print(f"{prompt}{line}")

                # Парсим и выполняем команду
                cmd_name, args = parse_input(line)

                if cmd_name in commands:
                    try:
                        result = commands[cmd_name](vfs, args)
                        if result:
                            print(result)
                    except Exception as e:
                        print(f"Ошибка в скрипте на строке {line_number}: {e}")
                elif cmd_name:
                    print(f"{vfs.name}: {cmd_name}: команда не найдена")

                print()  # Пустая строка для читаемости

    except Exception as e:
        print(f"Ошибка во время выполнения скрипта: {e}")

    print("-" * 50)
    print("Выполнение стартового скрипта завершено")


def parse_arguments():
    """
    Парсит параметры командной строки
    """
    parser = argparse.ArgumentParser(
        description='Эмулятор командной строки ОС - настраиваемая среда',
        epilog='Пример: python3 emulator.py --vfs_path ./my_vfs --startup_script ./init.txt'
    )

    parser.add_argument(
        '--vfs_path',
        help='Путь к физическому расположению VFS (для будущего использования)'
    )

    parser.add_argument(
        '--startup_script',
        help='Путь к стартовому скрипту с командами для выполнения'
    )

    return parser.parse_args()


def main_loop(vfs, prompt):
    """
    Основной цикл REPL (Read-Eval-Print Loop)
    """
    commands = {
        'ls': cmd_ls,
        'cd': cmd_cd,
        'exit': cmd_exit,
    }

    print("Вход в интерактивный режим. Введите 'exit' для выхода.")
    print("=" * 50)

    while True:
        try:
            user_input = input(f"{prompt} ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nЗавершение работы эмулятора")
            break

        cmd_name, args = parse_input(user_input)

        if not cmd_name:
            continue

        if cmd_name in commands:
            try:
                result = commands[cmd_name](vfs, args)
                if result:
                    print(result)
            except Exception as e:
                print(f"Ошибка выполнения команды {cmd_name}: {e}")
        else:
            print(f"{vfs.name}: {cmd_name}: команда не найдена")


def main():
    """
    Главная функция с поддержкой конфигурации
    """
    # Парсим аргументы командной строки
    args = parse_arguments()

    # Отладочный вывод всех заданных параметров
    print("=== Конфигурация эмулятора ===")
    print(f"Путь к VFS: {args.vfs_path or 'Не указан'}")
    print(f"Стартовый скрипт: {args.startup_script or 'Не указан'}")
    print("=" * 40)

    # Инициализация VFS
    vfs = VFS()
    prompt = f"{vfs.name} $"

    # Выполняем стартовый скрипт если указан
    if args.startup_script:
        run_startup_script(args.startup_script, vfs, prompt)

    # Запускаем интерактивный режим
    main_loop(vfs, prompt)


if __name__ == "__main__":
    main()
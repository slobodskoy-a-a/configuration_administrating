#!/usr/bin/env python3
"""
Эмулятор командной строки ОС (Вариант 20)
Этап 1: REPL - минимальный прототип
"""

import sys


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


def main_loop():
    """
    Основной цикл REPL (Read-Eval-Print Loop)
    """
    # Инициализация VFS (пока только имя)
    vfs = VFS()

    # Словарь доступных команд
    commands = {
        'ls': cmd_ls,
        'cd': cmd_cd,
        'exit': cmd_exit,
    }

    print("=== Эмулятор командной строки ОС ===")
    print("Доступные команды: ls, cd, exit")
    print("Для выхода введите 'exit'")
    print("=" * 40)

    while True:
        try:
            # Формируем приглашение с именем VFS
            user_input = input(f"{vfs.name} $ ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nЗавершение работы эмулятора")
            break

        # Парсим ввод
        cmd_name, args = parse_input(user_input)

        # Пропускаем пустые строки
        if not cmd_name:
            continue

        # Выполняем команду
        if cmd_name in commands:
            try:
                result = commands[cmd_name](vfs, args)
                if result:
                    print(result)
            except Exception as e:
                print(f"Ошибка выполнения команды {cmd_name}: {e}")
        else:
            print(f"{vfs.name}: {cmd_name}: команда не найдена")


def demonstrate_prototype():
    """
    Демонстрация работы прототипа в интерактивном режиме
    """
    print("Демонстрация работы эмулятора:")
    print()

    # Тестовые случаи
    test_cases = [
        "ls",
        "ls /home/user",
        "cd",
        "cd /var/log",
        "unknown_command",
        "ls arg1 arg2 arg3",
        "exit"
    ]

    vfs = VFS()
    commands = {
        'ls': cmd_ls,
        'cd': cmd_cd,
        'exit': cmd_exit,
    }

    for test_input in test_cases:
        print(f"{vfs.name} $ {test_input}")
        cmd_name, args = parse_input(test_input)

        if cmd_name in commands:
            try:
                result = commands[cmd_name](vfs, args)
                if result:
                    print(result)
            except Exception as e:
                print(f"Ошибка выполнения: {e}")
        elif cmd_name:
            print(f"{vfs.name}: {cmd_name}: команда не найдена")
        print()


if __name__ == "__main__":
    # Если передан аргумент 'demo', показываем демонстрацию
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demonstrate_prototype()
    else:
        # Иначе запускаем интерактивный режим
        main_loop()
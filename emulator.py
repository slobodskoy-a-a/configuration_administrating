#!/usr/bin/env python3
"""
Эмулятор командной строки ОС (Вариант 20)
Этап 3: VFS - подключаем виртуальную файловую систему
"""

import sys
import argparse
import os
import json
import base64


class VFSNode:
    """Узел виртуальной файловой системы"""

    def __init__(self, name, node_type="file", content=""):
        self.name = name
        self.type = node_type  # "file" или "directory"
        self.content = content
        self.children = {} if node_type == "directory" else None


class VFS:
    """Виртуальная файловая система"""

    def __init__(self):
        self.name = "VFS20"
        self.root = VFSNode("/", "directory")
        self.current_path = "/"
        self.physical_path = None

    def load_from_json(self, json_path):
        """
        Загружает VFS из JSON-файла
        """
        try:
            if not os.path.exists(json_path):
                raise FileNotFoundError(f"Файл VFS не найден: {json_path}")

            with open(json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            self.physical_path = json_path
            self.root = VFSNode("/", "directory")
            self._build_tree(self.root, data)
            print(f"VFS загружена из {json_path}")
            return True

        except json.JSONDecodeError:
            print(f"Ошибка: Неверный формат JSON в файле {json_path}")
            return False
        except Exception as e:
            print(f"Ошибка загрузки VFS: {e}")
            return False

    def _build_tree(self, node, data):
        """
        Рекурсивно строит дерево VFS из JSON данных
        """
        if isinstance(data, dict):
            for name, content in data.items():
                if isinstance(content, dict):
                    # Это директория
                    new_node = VFSNode(name, "directory")
                    node.children[name] = new_node
                    self._build_tree(new_node, content)
                else:
                    # Это файл
                    if content.startswith("base64:"):
                        # Декодируем base64
                        try:
                            decoded_content = base64.b64decode(content[7:]).decode('utf-8')
                            content = decoded_content
                        except:
                            content = "[binary data]"
                    new_node = VFSNode(name, "file", str(content))
                    node.children[name] = new_node

    def get_current_directory(self):
        """
        Возвращает текущую директорию
        """
        if self.current_path == "/":
            return self.root

        path_parts = self.current_path.strip("/").split("/")
        current = self.root
        for part in path_parts:
            if part and part in current.children and current.children[part].type == "directory":
                current = current.children[part]
            else:
                return None
        return current

    def find_node(self, path):
        """
        Находит узел по указанному пути
        """
        if path.startswith("/"):
            # Абсолютный путь
            path_parts = path.strip("/").split("/")
            current = self.root
        else:
            # Относительный путь
            path_parts = path.split("/")
            current = self.get_current_directory()
            if current is None:
                return None

        for part in path_parts:
            if not part or part == ".":
                continue
            elif part == "..":
                # Переход на уровень выше (упрощенная реализация)
                if current != self.root:
                    # В реальной реализации нужно вычислять родительскую директорию
                    pass
                continue

            if part in current.children:
                current = current.children[part]
            else:
                return None

        return current

    def save_to_json(self, output_path):
        """
        Сохраняет текущее состояние VFS в JSON файл
        """
        try:
            data = self._serialize_tree(self.root)
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"VFS сохранена в {output_path}")
            return True
        except Exception as e:
            print(f"Ошибка сохранения VFS: {e}")
            return False

    def _serialize_tree(self, node):
        """
        Рекурсивно сериализует дерево VFS в словарь
        """
        if node.type == "file":
            # Для бинарных данных можно использовать base64, но пока просто текст
            if any(char in node.content for char in ['\x00', '\xff', '\xfe']):
                return f"base64:{base64.b64encode(node.content.encode('utf-8')).decode('utf-8')}"
            return node.content
        else:
            result = {}
            for name, child_node in node.children.items():
                result[name] = self._serialize_tree(child_node)
            return result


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


def cmd_vfs_save(vfs, args):
    """
    Команда vfs-save - сохраняет состояние VFS на диск
    """
    if not args:
        return "Ошибка: укажите путь для сохранения"

    output_path = args[0]
    if vfs.save_to_json(output_path):
        return f"VFS успешно сохранена в {output_path}"
    else:
        return "Ошибка при сохранении VFS"


def cmd_vfs_info(vfs, args):
    """
    Команда vfs-info - выводит информацию о загруженной VFS
    """
    info = f"Имя VFS: {vfs.name}\n"
    info += f"Текущий путь: {vfs.current_path}\n"
    info += f"Физический путь: {vfs.physical_path or 'Не указан'}\n"
    info += f"Корневая директория: {len(vfs.root.children)} элементов"
    return info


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
        'vfs-save': cmd_vfs_save,
        'vfs-info': cmd_vfs_info,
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

                # Отображаем введенную команду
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
        epilog='Пример: python3 emulator.py --vfs_path ./my_vfs.json --startup_script ./init.txt'
    )

    parser.add_argument(
        '--vfs_path',
        help='Путь к файлу VFS в формате JSON'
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
        'vfs-save': cmd_vfs_save,
        'vfs-info': cmd_vfs_info,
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

    # Загружаем VFS если указан путь
    if args.vfs_path:
        if not vfs.load_from_json(args.vfs_path):
            print("Продолжение работы с пустой VFS")

    # Выполняем стартовый скрипт если указан
    if args.startup_script:
        run_startup_script(args.startup_script, vfs, prompt)

    # Запускаем интерактивный режим
    main_loop(vfs, prompt)


if __name__ == "__main__":
    main()
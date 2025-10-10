#!/usr/bin/env python3
"""
Эмулятор командной строки ОС (Вариант 20)
Этап 4: Основные команды - реализуем логику работы с VFS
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
        self.current_node = self.root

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
            self.current_node = self.root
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

    def change_directory(self, path):
        """
        Изменяет текущую директорию (команда cd)
        """
        if not path or path == "~":
            # Домашняя директория - корень
            self.current_node = self.root
            self.current_path = "/"
            return True

        if path.startswith("/"):
            # Абсолютный путь
            target_node = self.root
            path_parts = path.strip("/").split("/")
        else:
            # Относительный путь
            target_node = self.current_node
            path_parts = path.split("/")

        for part in path_parts:
            if not part or part == ".":
                continue
            elif part == "..":
                # Переход на уровень выше (упрощенная реализация)
                if target_node != self.root:
                    # В реальной системе нужно отслеживать родительские узлы
                    # Для простоты возвращаемся в корень
                    target_node = self.root
                    self.current_path = "/"
                continue

            if part in target_node.children and target_node.children[part].type == "directory":
                target_node = target_node.children[part]
            else:
                return False

        self.current_node = target_node
        # Обновляем текущий путь
        if path.startswith("/"):
            self.current_path = path if path != "/" else "/"
        else:
            # Для относительных путей упрощаем - всегда корень
            self.current_path = "/"
        return True

    def list_directory(self, path=None):
        """
        Список содержимого директории (команда ls)
        """
        if path:
            target_node = self._find_node(path)
            if not target_node:
                return None
        else:
            target_node = self.current_node

        if target_node.type != "directory":
            return None

        items = []
        for name, node in target_node.children.items():
            if node.type == "directory":
                items.append(f"{name}/")
            else:
                items.append(name)

        return sorted(items)

    def find_files(self, pattern, start_path=None):
        """
        Поиск файлов по шаблону (команда find)
        """
        if start_path:
            start_node = self._find_node(start_path)
            if not start_node:
                return []
        else:
            start_node = self.current_node

        results = []
        self._find_recursive(start_node, pattern, "", results)
        return results

    def _find_recursive(self, node, pattern, current_path, results):
        """
        Рекурсивный поиск файлов
        """
        for name, child_node in node.children.items():
            full_path = f"{current_path}/{name}" if current_path else name

            if pattern in name:
                results.append(full_path)

            if child_node.type == "directory":
                self._find_recursive(child_node, pattern, full_path, results)

    def uniq_content(self, file_path):
        """
        Убирает соседние дубликаты строк (команда uniq)
        """
        node = self._find_node(file_path)
        if not node or node.type != "file":
            return None

        lines = node.content.split('\n')
        unique_lines = []
        prev_line = None

        for line in lines:
            if line != prev_line:
                unique_lines.append(line)
                prev_line = line

        return '\n'.join(unique_lines)

    def _find_node(self, path):
        """
        Находит узел по указанному пути
        """
        if path.startswith("/"):
            # Абсолютный путь
            target_node = self.root
            path_parts = path.strip("/").split("/")
        else:
            # Относительный путь
            target_node = self.current_node
            path_parts = path.split("/")

        for part in path_parts:
            if not part or part == ".":
                continue
            elif part == "..":
                # Упрощенная реализация - возврат в корень
                target_node = self.root
                continue

            if part in target_node.children:
                target_node = target_node.children[part]
            else:
                return None

        return target_node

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
    Команда ls - показывает содержимое текущей директории
    """
    path = args[0] if args else None
    items = vfs.list_directory(path)

    if items is None:
        return f"ls: невозможно получить доступ к '{path}': Нет такого файла или каталога"

    if not items:
        return ""  # Пустая директория

    # Выводим в несколько колонок для красоты
    return "  ".join(items)


def cmd_cd(vfs, args):
    """
    Команда cd - изменяет текущую директорию
    """
    if not args:
        # Без аргументов - переход в корень
        path = "/"
    else:
        path = args[0]

    if vfs.change_directory(path):
        return ""  # Успешная смена директории не выводит ничего
    else:
        return f"cd: {path}: Нет такого файла или каталога"


def cmd_find(vfs, args):
    """
    Команда find - поиск файлов по шаблону
    """
    if not args:
        return "find: укажите шаблон для поиска"

    pattern = args[0]
    start_path = args[1] if len(args) > 1 else None

    results = vfs.find_files(pattern, start_path)

    if not results:
        return f"Файлы с шаблоном '{pattern}' не найдены"

    return "\n".join(results)


def cmd_uniq(vfs, args):
    """
    Команда uniq - убирает соседние дубликаты строк
    """
    if not args:
        return "uniq: укажите файл"

    file_path = args[0]
    result = vfs.uniq_content(file_path)

    if result is None:
        return f"uniq: {file_path}: Нет такого файла или каталога"

    return result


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
    info += f"Элементов в текущей директории: {len(vfs.current_node.children) if vfs.current_node.children else 0}"
    return info


def cmd_pwd(vfs, args):
    """
    Команда pwd - показывает текущую директорию
    """
    return vfs.current_path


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
        'find': cmd_find,
        'uniq': cmd_uniq,
        'pwd': cmd_pwd,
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
        'find': cmd_find,
        'uniq': cmd_uniq,
        'pwd': cmd_pwd,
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
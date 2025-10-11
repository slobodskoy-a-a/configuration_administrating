# Эмулятор командной строки ОС

## 1. Общее описание

Эмулятор командной строки ОС - это программное обеспечение, имитирующее работу командной оболочки UNIX-подобных операционных систем. Проект реализован на языке Python и предоставляет виртуальную файловую систему (VFS) с поддержкой основных команд для навигации, поиска и управления файлами.

**Основные характеристики:**
- Консольный интерфейс (CLI)
- Виртуальная файловая система в памяти
- Поддержка 12 команд
- Загрузка и сохранение состояния VFS в JSON
- Выполнение скриптов команд

**Технические детали:**
- Язык программирования: Python 3.6+
- Архитектура: объектно-ориентированная
- Формат данных: JSON для сериализации VFS
- Лицензия: учебный проект

## 2. Описание всех функций и настроек

### Основные модули системы

#### VFS (Виртуальная файловая система)
- **VFSNode** - базовый элемент системы (файл/директория)
- **VFS** - менеджер файловой системы с методами навигации и управления
- Поддержка древовидной структуры данных
- Сериализация в JSON формат

#### Система команд
- **12 реализованных команд**: ls, cd, pwd, find, uniq, mkdir, rmdir, touch, vfs-info, vfs-save, help, exit
- Модульная архитектура - каждая команда как отдельная функция
- Единый интерфейс выполнения команд

#### Обработка ввода
- Парсер командной строки
- Поддержка аргументов команд
- Обработка ошибок ввода
- Поддержка скриптов с комментариями

### Настройки и конфигурация

#### Параметры командной строки
```bash
--vfs_path <путь>      # Загрузка VFS из JSON файла
--script <путь>        # Выполнение скрипта с командами
--command <команда>    # Выполнение отдельной команды
```
#### Формат файлов VFS
```json
{
  "директория": {
    "файл.txt": "содержимое",
    "вложенная_директория": {
      "файл2.txt": "base64:закодированные_данные"
    }
  }
}
```
#### Формат скриптов
```bash
# Комментарии поддерживаются
команда аргумент1 аргумент2
```
## 3. Описание команд для сборки проекта и запуска тестов
**Требования к системе:**
- Python 3.6 или выше
- Доступ к командной строке/терминалу
- Права на выполнение файлов
### Установка и запуск
#### Клонирование репозитория
```bash
git clone <URL-репозитория>
cd emulator-os
```
#### Запуск без дополнительной установки
```bash
# Основной эмулятор
python3 emulator.py --help

# Демонстрация всех этапов
python3 demo_scripts.py

# Тестирование консольного интерфейса
python3 demo_cli.py
```
#### Запуск тестов
```bash
# Тестирование этапа 1 - REPL
python3 emulator.py demo

# Тестирование этапа 2 - Конфигурация
python3 emulator.py --startup_script test_script1.txt

# Тестирование этапа 3 - VFS
python3 emulator.py --vfs_path simple_vfs.json --script vfs_test_script.txt

# Тестирование этапа 4 - Основные команды
python3 emulator.py --vfs_path advanced_vfs.json --script stage4_test_script.txt

# Тестирование этапа 5 - Дополнительные команды
python3 emulator.py --script stage5_test_script.txt

# Полное тестирование
python3 demo_scripts.py
```
#### Создание тестовых данных
```bash
# Создание тестовых VFS файлов
python3 demo_vfs.py

# Создание тестовых скриптов
python3 demo_stage4.py

# Создание данных для CLI тестирования
python3 demo_cli.py
```
## 4. Примеры использования
### Пример 1: Анализ существующей VFS
```bash
# Загрузка VFS и получение информации
python3 emulator.py --vfs_path data.json --command "vfs-info"

# Просмотр структуры файлов
python3 emulator.py --vfs_path data.json --command "ls" --command "find .txt"

# Рекурсивный поиск и фильтрация
python3 emulator.py --vfs_path logs.json --command "cd /var/log" --command "uniq system.log"
```
### Пример 2: Создание структуры проекта
```bash
# Создание новой структуры с нуля
python3 emulator.py --command "mkdir myproject" \
                   --command "mkdir myproject/src" \
                   --command "mkdir myproject/docs" \
                   --command "touch myproject/README.md" \
                   --command "touch myproject/src/main.py" \
                   --command "vfs-save project_structure.json"
```
### Пример 3: Пакетная обработка через скрипт
```bash
# Создание скрипта
cat > workflow.txt << 'EOF'
vfs-info
mkdir temp
cd temp
touch file1.txt
touch file2.log
ls
find .txt
cd /
vfs-save result.json
vfs-info
EOF

# Выполнение скрипта
python3 emulator.py --script workflow.txt
```
### Пример 4: Интерактивное использование
```bash
# Запуск интерактивного режима (для тестирования)
python3 emulator.py

# В интерактивном режиме доступны команды:
VFS20 $ ls
VFS20 $ cd home
VFS20 $ find .txt
VFS20 $ help
VFS20 $ exit
```
### Пример 5: Комплексный workflow
```bash
# Создание и анализ структуры
python3 emulator.py --vfs_path existing_data.json --command "vfs-info" --command "ls /home" --command "find .config"

# Модификация и сохранение
python3 emulator.py --vfs_path existing_data.json --command "mkdir new_directory" --command "touch new_directory/file.txt" --command "vfs-save modified_data.json"
```
## Список публичных git-сервисов для репозиториев ПР:
- Github: https://github.com/slobodskoy-a-a/confi   guration_administrating/tree/master

@echo off
REM test1.bat - Базовый тест эмулятора
echo Запуск базового теста эмулятора...
echo.

echo 1. Тестирование команды vfs-info:
python emulator.py --command "vfs-info"
echo.

echo 2. Тестирование команды ls:
python emulator.py --command "ls"
echo.

echo 3. Создание тестовой структуры:
python emulator.py --command "mkdir test_folder" --command "touch test_folder/file1.txt" --command "ls test_folder"
echo.

echo 4. Сохранение VFS:
python emulator.py --command "vfs-save test_output.json"
echo.

echo Тестирование завершено!
pause
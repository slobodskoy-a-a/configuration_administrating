@echo off
REM test2.bat - Тест с созданием сложной структуры
echo Запуск теста создания сложной структуры...
echo.

echo Создание структуры проекта:
python emulator.py --command "mkdir myproject" ^
 --command "mkdir myproject/src" ^
 --command "mkdir myproject/docs" ^
 --command "mkdir myproject/tests" ^
 --command "touch myproject/README.md" ^
 --command "touch myproject/src/main.py" ^
 --command "touch myproject/src/utils.py" ^
 --command "touch myproject/docs/manual.txt" ^
 --command "touch myproject/tests/test_basic.py" ^
 --command "ls myproject"

echo.
echo Просмотр структуры src:
python emulator.py --command "ls myproject/src"

echo.
echo Поиск .py файлов:
python emulator.py --command "find .py"

echo.
echo Сохранение структуры:
python emulator.py --command "vfs-save project_structure.json"

echo.
echo Тестирование завершено!
pause
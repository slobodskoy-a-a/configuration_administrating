@echo off
REM test4.bat - Тест обработки файлов с uniq
echo Запуск теста обработки файлов...
echo.

echo Создание тестового файла с дубликатами...
echo Создание файла с повторяющимися строками > duplicates.txt
echo строка1 >> duplicates.txt
echo строка1 >> duplicates.txt
echo строка2 >> duplicates.txt
echo строка2 >> duplicates.txt
echo строка2 >> duplicates.txt
echo строка3 >> duplicates.txt

echo Тестирование команды uniq:
python emulator.py --command "touch test_file" --command "uniq test_file"

echo.
echo Очистка временных файлов...
del duplicates.txt

echo Тестирование завершено!
pause
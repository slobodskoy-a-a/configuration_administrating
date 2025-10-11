@echo off
REM test3.bat - Тест работы со скриптами
echo Запуск теста работы со скриптами...
echo.

echo Создание тестового скрипта...
echo vfs-info > test_script.txt
echo mkdir temp >> test_script.txt
echo cd temp >> test_script.txt
echo touch file1.txt >> test_script.txt
echo touch file2.txt >> test_script.txt
echo ls >> test_script.txt
echo find .txt >> test_script.txt
echo cd / >> test_script.txt
echo vfs-save script_result.json >> test_script.txt
echo vfs-info >> test_script.txt

echo Выполнение скрипта:
python emulator.py --script test_script.txt

echo.
echo Очистка временных файлов...
del test_script.txt

echo Тестирование завершено!
pause
@echo off
REM full_test.bat - Полный тест всех функций
echo Запуск полного тестирования эмулятора...
echo.

echo === ТЕСТ 1: Базовые команды ===
call test1.bat

echo.
echo === ТЕСТ 2: Создание структуры ===
call test2.bat

echo.
echo === ТЕСТ 3: Работа со скриптами ===
call test3.bat

echo.
echo === ТЕСТ 4: Обработка файлов ===
call test4.bat

echo.
echo Все тесты завершены успешно!
echo.
pause
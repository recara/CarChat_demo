@echo off
echo Запуск демонстрации телеграм-бота консультанта по запчастям
echo ============================================================
echo.

echo Установка зависимостей...
pip install -r requirements.txt

echo.
echo Запуск демонстрации...
python demo.py

echo.
echo Демонстрация завершена!
pause


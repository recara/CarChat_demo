#!/usr/bin/env python3
"""
Демонстрационный скрипт для тестирования функциональности бота
без необходимости запуска Telegram API
"""

from xml_parser import parser
from yandex_ai import yandex_ai
import json

def demo_xml_parsing():
    """Демонстрация парсинга XML данных"""
    print("🔧 Демонстрация парсинга XML данных")
    print("=" * 50)
    
    # Загружаем демо-данные
    print("Загружаем демо-данные (первые 100 записей)...")
    parts = parser.get_demo_data()
    print(f"Загружено запчастей: {len(parts)}")
    
    if parts:
        print("\n📋 Примеры запчастей:")
        for i, part in enumerate(parts[:3], 1):
            print(f"\n{i}. {part.get('name', 'Не указано')}")
            print(f"   Цена: {part.get('price', '0')} {part.get('currency', 'руб.')}")
            print(f"   Марка: {part.get('firm', 'Не указано')}")
            print(f"   Модель: {part.get('model', 'Не указано')}")
            print(f"   Группа: {part.get('group', 'Не указано')}")
            print(f"   Наличие: {part.get('presence', 'Не указано')}")
    
    return parts

def demo_search_functionality(parts):
    """Демонстрация поиска"""
    print("\n🔍 Демонстрация поиска")
    print("=" * 50)
    
    # Поиск по марке
    print("\nПоиск по марке 'TOYOTA':")
    toyota_parts = parser.get_parts_by_brand('TOYOTA', limit=3)
    for i, part in enumerate(toyota_parts, 1):
        print(f"{i}. {part.get('name', 'Не указано')} - {part.get('price', '0')} {part.get('currency', 'руб.')}")
    
    # Поиск по группе
    print("\nПоиск по группе 'Мелкие запчасти':")
    small_parts = parser.get_parts_by_group('Мелкие запчасти', limit=3)
    for i, part in enumerate(small_parts, 1):
        print(f"{i}. {part.get('name', 'Не указано')} - {part.get('price', '0')} {part.get('currency', 'руб.')}")
    
    # Общий поиск
    print("\nПоиск по запросу 'термостат':")
    search_results = parser.search_parts('термостат', limit=3)
    for i, part in enumerate(search_results, 1):
        print(f"{i}. {part.get('name', 'Не указано')} - {part.get('price', '0')} {part.get('currency', 'руб.')}")

def demo_ai_functionality():
    """Демонстрация AI функциональности"""
    print("\n🤖 Демонстрация AI функциональности")
    print("=" * 50)
    
    # Тестовые запросы
    test_queries = [
        "Привет! Нужен фильтр для Toyota Camry",
        "Ищу тормозные колодки для Honda Civic 2015",
        "Покажи запчасти для двигателя",
        "Спасибо за помощь!",
        "Что у вас есть для Nissan?"
    ]
    
    for query in test_queries:
        print(f"\n👤 Пользователь: {query}")
        
        # Анализ намерений
        intent = yandex_ai.analyze_user_intent(query)
        print(f"🎯 Намерение: {intent}")
        
        # Генерация ответа (в демо-режиме используем fallback)
        response = yandex_ai._get_fallback_response(query)
        print(f"🤖 Бот: {response}")

def demo_available_data():
    """Демонстрация доступных данных"""
    print("\n📊 Статистика доступных данных")
    print("=" * 50)
    
    # Доступные марки
    brands = parser.get_available_brands()
    print(f"Доступные марки автомобилей ({len(brands)}):")
    for brand in brands[:10]:  # Показываем первые 10
        print(f"  • {brand}")
    if len(brands) > 10:
        print(f"  ... и еще {len(brands) - 10} марок")
    
    # Доступные группы
    groups = parser.get_available_groups()
    print(f"\nДоступные группы запчастей ({len(groups)}):")
    for group in groups:
        print(f"  • {group}")

def demo_bot_commands():
    """Демонстрация команд бота"""
    print("\n🤖 Демонстрация команд бота")
    print("=" * 50)
    
    commands = {
        "/start": "Начать работу с ботом",
        "/help": "Показать справку",
        "/search": "Поиск запчастей",
        "/catalog": "Просмотр каталога"
    }
    
    for command, description in commands.items():
        print(f"{command} - {description}")
    
    print("\nПримеры текстовых запросов:")
    examples = [
        "Нужен фильтр для Toyota Camry",
        "Ищу тормозные колодки для Honda",
        "Покажи запчасти для двигателя Nissan",
        "Что есть для Mazda CX-5?",
        "Нужны свечи зажигания"
    ]
    
    for example in examples:
        print(f"  • {example}")

def main():
    """Основная функция демонстрации"""
    print("🚀 Демонстрация телеграм-бота консультанта по запчастям")
    print("=" * 60)
    
    try:
        # Демонстрация парсинга XML
        parts = demo_xml_parsing()
        
        if not parts:
            print("❌ Ошибка: Не удалось загрузить данные из XML файла")
            return
        
        # Демонстрация поиска
        demo_search_functionality(parts)
        
        # Демонстрация AI
        demo_ai_functionality()
        
        # Демонстрация доступных данных
        demo_available_data()
        
        # Демонстрация команд
        demo_bot_commands()
        
        print("\n✅ Демонстрация завершена успешно!")
        print("\nДля запуска бота выполните:")
        print("1. Создайте файл .env с вашими токенами")
        print("2. Установите зависимости: pip install -r requirements.txt")
        print("3. Запустите бота: python bot.py")
        
    except Exception as e:
        print(f"❌ Ошибка при демонстрации: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()


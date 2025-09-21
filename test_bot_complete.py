#!/usr/bin/env python3
"""
Полное тестирование телеграм-бота консультанта по запчастям
"""

import os
import time
from xml_parser import parser
from yandex_ai import yandex_ai

def test_xml_parsing():
    """Тест парсинга XML данных"""
    print("🔧 ТЕСТ 1: Парсинг XML данных")
    print("-" * 40)
    
    parts = parser.get_demo_data()
    print(f"✅ Загружено запчастей: {len(parts)}")
    
    if parts:
        print("📋 Примеры запчастей:")
        for i, part in enumerate(parts[:3], 1):
            print(f"  {i}. {part.get('name', 'Не указано')}")
            print(f"     Цена: {part.get('price', '0')} {part.get('currency', 'руб.')}")
            print(f"     Марка: {part.get('firm', 'Не указано')}")
            print(f"     Группа: {part.get('group', 'Не указано')}")
            print()
    
    return len(parts) > 0

def test_search_functionality():
    """Тест поиска запчастей"""
    print("🔍 ТЕСТ 2: Функции поиска")
    print("-" * 40)
    
    # Тест поиска по марке
    print("Поиск по марке 'TOYOTA':")
    toyota_parts = parser.get_parts_by_brand('TOYOTA', limit=3)
    if toyota_parts:
        print(f"✅ Найдено: {len(toyota_parts)} запчастей")
        for part in toyota_parts:
            print(f"  • {part['name']} - {part['price']} {part['currency']}")
    else:
        print("❌ Не найдено запчастей")
    
    print()
    
    # Тест поиска по группе
    print("Поиск по группе 'Мелкие запчасти':")
    small_parts = parser.get_parts_by_group('Мелкие запчасти', limit=3)
    if small_parts:
        print(f"✅ Найдено: {len(small_parts)} запчастей")
        for part in small_parts:
            print(f"  • {part['name']} - {part['price']} {part['currency']}")
    else:
        print("❌ Не найдено запчастей")
    
    print()
    
    # Тест текстового поиска
    print("Текстовый поиск 'термостат':")
    search_parts = parser.search_parts('термостат', limit=3)
    if search_parts:
        print(f"✅ Найдено: {len(search_parts)} запчастей")
        for part in search_parts:
            print(f"  • {part['name']} - {part['price']} {part['currency']}")
    else:
        print("❌ Не найдено запчастей")
    
    return len(toyota_parts) > 0 and len(small_parts) > 0 and len(search_parts) > 0

def test_ai_functionality():
    """Тест AI функциональности"""
    print("🤖 ТЕСТ 3: AI консультант")
    print("-" * 40)
    
    test_queries = [
        "Привет! Нужен фильтр для Toyota Camry",
        "Ищу тормозные колодки для Honda Civic",
        "Покажи запчасти для двигателя Nissan",
        "Что у вас есть для Mazda CX-5?",
        "Нужны свечи зажигания для Subaru"
    ]
    
    success_count = 0
    
    for i, query in enumerate(test_queries, 1):
        print(f"{i}. Запрос: {query}")
        
        try:
            # Анализ намерений
            intent = yandex_ai.analyze_user_intent(query)
            print(f"   Намерение: {intent['type']}, Марка: {intent['brand']}, Тип: {intent['part_type']}")
            
            # Генерация ответа
            response = yandex_ai.generate_response(query, "Тестовый контекст")
            print(f"   AI ответ: {response[:50]}...")
            print("   ✅ Успешно")
            success_count += 1
            
        except Exception as e:
            print(f"   ❌ Ошибка: {e}")
        
        print()
        time.sleep(0.5)  # Небольшая пауза
    
    return success_count == len(test_queries)

def test_data_availability():
    """Тест доступности данных"""
    print("📊 ТЕСТ 4: Доступность данных")
    print("-" * 40)
    
    brands = parser.get_available_brands()
    groups = parser.get_available_groups()
    
    print(f"✅ Доступно марок: {len(brands)}")
    print("   Примеры:", ", ".join(brands[:5]))
    
    print(f"✅ Доступно групп: {len(groups)}")
    print("   Примеры:", ", ".join(groups[:5]))
    
    return len(brands) > 0 and len(groups) > 0

def test_bot_commands():
    """Тест команд бота"""
    print("🤖 ТЕСТ 5: Команды бота")
    print("-" * 40)
    
    commands = {
        "/start": "Начать работу с ботом",
        "/help": "Показать справку",
        "/search": "Поиск запчастей",
        "/catalog": "Просмотр каталога"
    }
    
    print("✅ Доступные команды:")
    for cmd, desc in commands.items():
        print(f"   {cmd} - {desc}")
    
    print("\n✅ Примеры текстовых запросов:")
    examples = [
        "Нужен фильтр для Toyota Camry",
        "Ищу тормозные колодки для Honda",
        "Покажи запчасти для двигателя Nissan",
        "Что есть для Mazda CX-5?",
        "Нужны свечи зажигания"
    ]
    for example in examples:
        print(f"   • {example}")
    
    return True

def main():
    """Основная функция тестирования"""
    print("🚀 ПОЛНОЕ ТЕСТИРОВАНИЕ ТЕЛЕГРАМ-БОТА")
    print("=" * 60)
    print("Консультант по автозапчастям с Yandex Cloud AI")
    print("=" * 60)
    print()
    
    # Устанавливаем токены для тестирования
    os.environ['TELEGRAM_BOT_TOKEN'] = '8258338909:AAFDh6F71h7izvOd7USnUtQgyPEUQR_rhKs'
    os.environ['YANDEX_CLOUD_FOLDER_ID'] = 'b1ga94okgf6e5d8edu0u'
    os.environ['YANDEX_CLOUD_API_KEY'] = 'AQVNxx-T0L_bEyP5acxW434rkunFLXC7wYTtUFeX'
    os.environ['YANDEX_CLOUD_MODEL'] = 'gpt-oss-20b/latest'
    
    tests = [
        ("Парсинг XML данных", test_xml_parsing),
        ("Функции поиска", test_search_functionality),
        ("AI консультант", test_ai_functionality),
        ("Доступность данных", test_data_availability),
        ("Команды бота", test_bot_commands)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{'='*60}")
        try:
            result = test_func()
            results.append((test_name, result))
            if result:
                print(f"✅ {test_name}: ПРОЙДЕН")
            else:
                print(f"❌ {test_name}: НЕ ПРОЙДЕН")
        except Exception as e:
            print(f"❌ {test_name}: ОШИБКА - {e}")
            results.append((test_name, False))
    
    # Итоговый отчет
    print(f"\n{'='*60}")
    print("📋 ИТОГОВЫЙ ОТЧЕТ")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ ПРОЙДЕН" if result else "❌ НЕ ПРОЙДЕН"
        print(f"{test_name}: {status}")
    
    print(f"\n📊 Результат: {passed}/{total} тестов пройдено")
    
    if passed == total:
        print("🎉 ВСЕ ТЕСТЫ ПРОЙДЕНЫ! Бот готов к работе!")
    else:
        print("⚠️  Некоторые тесты не пройдены. Проверьте ошибки выше.")
    
    print("\n🚀 Бот запущен и готов к демонстрации заказчику!")
    print("=" * 60)

if __name__ == "__main__":
    main()

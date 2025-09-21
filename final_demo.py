#!/usr/bin/env python3
"""
Финальная демонстрация телеграм-бота консультанта по запчастям
с полной интеграцией Yandex Cloud AI
"""

import os
from xml_parser import parser
from yandex_ai import yandex_ai

def main():
    print("🚀 ФИНАЛЬНАЯ ДЕМОНСТРАЦИЯ ТЕЛЕГРАМ-БОТА")
    print("=" * 60)
    print("Консультант по автозапчастям с Yandex Cloud AI")
    print("=" * 60)
    
    # Устанавливаем токены для тестирования
    os.environ['TELEGRAM_BOT_TOKEN'] = '8258338909:AAFDh6F71h7izvOd7USnUtQgyPEUQR_rhKs'
    os.environ['YANDEX_CLOUD_FOLDER_ID'] = 'b1ga94okgf6e5d8edu0u'
    os.environ['YANDEX_CLOUD_API_KEY'] = 'AQVNxx-T0L_bEyP5acxW434rkunFLXC7wYTtUFeX'
    os.environ['YANDEX_CLOUD_MODEL'] = 'gpt-oss-20b/latest'
    
    print("\n📊 1. ЗАГРУЗКА ДАННЫХ")
    print("-" * 30)
    parts = parser.get_demo_data()
    print(f"✅ Загружено запчастей: {len(parts)}")
    
    brands = parser.get_available_brands()
    groups = parser.get_available_groups()
    print(f"✅ Доступно марок: {len(brands)}")
    print(f"✅ Доступно групп: {len(groups)}")
    
    print("\n🤖 2. ТЕСТИРОВАНИЕ AI КОНСУЛЬТАНТА")
    print("-" * 40)
    
    # Тестовые сценарии
    scenarios = [
        {
            "query": "Привет! Нужен фильтр для Toyota Camry 2015",
            "description": "Приветствие + поиск фильтра"
        },
        {
            "query": "Ищу тормозные колодки для Honda Civic",
            "description": "Поиск тормозных колодок"
        },
        {
            "query": "Что у вас есть для двигателя Nissan?",
            "description": "Общий запрос по двигателю"
        },
        {
            "query": "Покажи запчасти для Mazda CX-5 2020",
            "description": "Запрос по конкретной модели"
        },
        {
            "query": "Нужны свечи зажигания для Subaru Outback",
            "description": "Поиск свечей зажигания"
        }
    ]
    
    for i, scenario in enumerate(scenarios, 1):
        print(f"\n📝 Сценарий {i}: {scenario['description']}")
        print(f"👤 Пользователь: {scenario['query']}")
        
        # Анализ намерений
        intent = yandex_ai.analyze_user_intent(scenario['query'])
        print(f"🎯 Намерение: {intent}")
        
        # Поиск запчастей
        if intent['brand']:
            found_parts = parser.get_parts_by_brand(intent['brand'], limit=3)
        elif intent['part_type']:
            found_parts = parser.get_parts_by_group(intent['part_type'], limit=3)
        else:
            found_parts = parser.search_parts(scenario['query'], limit=3)
        
        print(f"🔍 Найдено запчастей: {len(found_parts)}")
        
        # AI ответ
        try:
            ai_response = yandex_ai.generate_response(scenario['query'], f"Найдено {len(found_parts)} запчастей")
            print(f"🤖 AI ответ: {ai_response[:100]}...")
        except Exception as e:
            print(f"❌ Ошибка AI: {e}")
        
        print("-" * 50)
    
    print("\n🔍 3. ДЕМОНСТРАЦИЯ ПОИСКА")
    print("-" * 30)
    
    # Поиск по марке
    print("Поиск по марке 'TOYOTA':")
    toyota_parts = parser.get_parts_by_brand('TOYOTA', limit=3)
    for part in toyota_parts:
        print(f"  • {part['name']} - {part['price']} {part['currency']}")
    
    # Поиск по группе
    print("\nПоиск по группе 'Мелкие запчасти':")
    small_parts = parser.get_parts_by_group('Мелкие запчасти', limit=3)
    for part in small_parts:
        print(f"  • {part['name']} - {part['price']} {part['currency']}")
    
    # Текстовый поиск
    print("\nПоиск по запросу 'термостат':")
    search_parts = parser.search_parts('термостат', limit=3)
    for part in search_parts:
        print(f"  • {part['name']} - {part['price']} {part['currency']}")
    
    print("\n📱 4. КОМАНДЫ БОТА")
    print("-" * 20)
    commands = [
        "/start - Начать работу с ботом",
        "/help - Показать справку", 
        "/search - Поиск запчастей",
        "/catalog - Просмотр каталога"
    ]
    for cmd in commands:
        print(f"  {cmd}")
    
    print("\n💡 5. ПРИМЕРЫ ЗАПРОСОВ")
    print("-" * 25)
    examples = [
        "Нужен фильтр для Toyota Camry",
        "Ищу тормозные колодки для Honda",
        "Покажи запчасти для двигателя Nissan",
        "Что есть для Mazda CX-5?",
        "Нужны свечи зажигания"
    ]
    for example in examples:
        print(f"  • {example}")
    
    print("\n🚀 6. ЗАПУСК БОТА")
    print("-" * 20)
    print("Для запуска бота выполните:")
    print("1. Установите зависимости: pip install -r requirements.txt")
    print("2. Создайте файл .env с токенами (см. tokens.txt)")
    print("3. Запустите: python bot.py")
    print("\nИли используйте готовые токены из tokens.txt")
    
    print("\n✅ ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА!")
    print("=" * 60)
    print("Бот готов к работе с заказчиком!")
    print("=" * 60)

if __name__ == "__main__":
    main()


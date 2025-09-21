#!/usr/bin/env python3
"""
Тестовый скрипт для проверки интеграции с Yandex Cloud AI
"""

from yandex_ai import yandex_ai
import time

def test_yandex_ai():
    """Тестирует работу Yandex Cloud AI"""
    print("🤖 Тестирование интеграции с Yandex Cloud AI")
    print("=" * 50)
    
    # Тестовые запросы
    test_queries = [
        "Привет! Нужен фильтр для Toyota Camry",
        "Ищу тормозные колодки для Honda Civic 2015",
        "Покажи запчасти для двигателя Nissan",
        "Что у вас есть для Mazda CX-5?",
        "Нужны свечи зажигания для Subaru Outback"
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{i}. Тестовый запрос: {query}")
        print("-" * 40)
        
        try:
            # Анализ намерений
            intent = yandex_ai.analyze_user_intent(query)
            print(f"🎯 Намерение: {intent}")
            
            # Генерация ответа через AI
            print("🤖 Генерирую ответ через Yandex AI...")
            start_time = time.time()
            
            response = yandex_ai.generate_response(query, "Пользователь ищет автозапчасти")
            
            end_time = time.time()
            response_time = end_time - start_time
            
            print(f"⏱️ Время ответа: {response_time:.2f} сек")
            print(f"💬 Ответ AI: {response}")
            
        except Exception as e:
            print(f"❌ Ошибка: {e}")
        
        print()
        time.sleep(1)  # Пауза между запросами
    
    print("✅ Тестирование завершено!")

def test_simple_query():
    """Простой тест одного запроса"""
    print("🔍 Простой тест Yandex AI")
    print("=" * 30)
    
    query = "Придумай заголовок для статьи о будущем ИИ"
    print(f"Запрос: {query}")
    
    try:
        response = yandex_ai.generate_response(query, "Пользователь просит придумать заголовок статьи")
        print(f"Ответ: {response}")
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    print("Выберите тест:")
    print("1. Полное тестирование")
    print("2. Простой тест")
    
    choice = input("Введите номер (1 или 2): ").strip()
    
    if choice == "1":
        test_yandex_ai()
    elif choice == "2":
        test_simple_query()
    else:
        print("Неверный выбор. Запускаю полное тестирование...")
        test_yandex_ai()


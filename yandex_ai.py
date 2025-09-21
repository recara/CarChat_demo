import requests
import json
from typing import Dict, List, Optional
from config import YANDEX_CLOUD_FOLDER_ID, YANDEX_CLOUD_API_KEY, YANDEX_CLOUD_MODEL

class YandexAI:
    def __init__(self, folder_id: str = YANDEX_CLOUD_FOLDER_ID, api_key: str = YANDEX_CLOUD_API_KEY, model: str = YANDEX_CLOUD_MODEL):
        self.folder_id = folder_id
        self.api_key = api_key
        self.model = model
        self.base_url = "https://llm.api.cloud.yandex.net/v1/chat/completions"
        
    def generate_response(self, user_message: str, context: str = "") -> str:
        """Генерирует ответ с помощью Yandex Cloud AI"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # Формируем промпт для AI
            system_prompt = self._create_prompt(user_message, context)
            
            data = {
                "model": f"gpt://{self.folder_id}/{self.model}",
                "messages": [
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    {
                        "role": "user", 
                        "content": user_message
                    }
                ],
                "temperature": 0.7,
                "max_tokens": 1000
            }
            
            response = requests.post(
                self.base_url,
                headers=headers,
                json=data,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            else:
                print(f"Ошибка Yandex AI: {response.status_code} - {response.text}")
                return self._get_fallback_response(user_message)
                
        except Exception as e:
            print(f"Ошибка при обращении к Yandex AI: {e}")
            return self._get_fallback_response(user_message)
    
    def _create_prompt(self, user_message: str, context: str) -> str:
        """Создает промпт для AI на основе контекста"""
        base_prompt = """Ты - консультант по автозапчастям. Твоя задача помочь клиенту найти нужные детали для его автомобиля.

Правила работы:
1. Отвечай вежливо и профессионально
2. Задавай уточняющие вопросы о марке, модели, году выпуска автомобиля
3. Предлагай альтернативы и объясняй разницу между запчастями
4. Если не знаешь точного ответа, честно говори об этом
5. Всегда уточняй детали перед рекомендацией
6. Используй эмодзи для лучшего восприятия

Доступные марки: Toyota, Honda, Nissan, Mazda, Subaru, Mitsubishi, Suzuki, Isuzu, Daihatsu, Lexus, Infiniti, Acura
Доступные группы запчастей: Двигатель, Трансмиссия, Подвеска, Тормозная система, Электрика, Кузов, Салон, Фильтры, Масла, Свечи зажигания

Контекст: {context}

Отвечай кратко и по делу."""
        
        return base_prompt.format(context=context)
    
    def _get_fallback_response(self, user_message: str) -> str:
        """Возвращает стандартный ответ при ошибке AI"""
        fallback_responses = [
            "Извините, у меня временные технические проблемы. Попробуйте переформулировать ваш вопрос.",
            "К сожалению, я не могу обработать ваш запрос прямо сейчас. Опишите, какую запчасть вы ищете?",
            "Давайте попробуем по-другому. Расскажите о вашем автомобиле: марка, модель, год выпуска?",
            "Я готов помочь с поиском запчастей! Уточните, пожалуйста, что именно вас интересует?"
        ]
        
        # Простая логика выбора ответа на основе ключевых слов
        message_lower = user_message.lower()
        
        if any(word in message_lower for word in ['привет', 'здравствуй', 'добрый']):
            return "Привет! 👋 Я помогу вам найти нужные автозапчасти. Расскажите о вашем автомобиле!"
        elif any(word in message_lower for word in ['спасибо', 'благодарю']):
            return "Пожалуйста! 😊 Рад был помочь. Если нужна еще какая-то запчасть - обращайтесь!"
        elif any(word in message_lower for word in ['пока', 'до свидания']):
            return "До свидания! 👋 Удачи на дорогах!"
        else:
            return "Расскажите, какую запчасть вы ищете? Укажите марку и модель автомобиля."
    
    def analyze_user_intent(self, message: str) -> Dict[str, str]:
        """Анализирует намерения пользователя"""
        message_lower = message.lower()
        
        intent = {
            "type": "general",
            "brand": "",
            "model": "",
            "part_type": "",
            "year": ""
        }
        
        # Поиск марки автомобиля
        brands = ['toyota', 'honda', 'nissan', 'mazda', 'subaru', 'mitsubishi', 'suzuki', 'isuzu', 'daihatsu', 'lexus', 'infiniti', 'acura']
        for brand in brands:
            if brand in message_lower:
                intent["brand"] = brand.title()
                break
        
        # Поиск типа запчасти
        part_types = {
            'фильтр': 'Фильтры',
            'масло': 'Масла',
            'свечи': 'Свечи зажигания',
            'тормоз': 'Тормозная система',
            'подвеска': 'Подвеска',
            'двигатель': 'Двигатель',
            'трансмиссия': 'Трансмиссия',
            'электрика': 'Электрика',
            'кузов': 'Кузов',
            'салон': 'Салон'
        }
        
        for keyword, part_type in part_types.items():
            if keyword in message_lower:
                intent["part_type"] = part_type
                break
        
        # Определение типа запроса
        if any(word in message_lower for word in ['найти', 'поиск', 'нужна', 'ищу']):
            intent["type"] = "search"
        elif any(word in message_lower for word in ['каталог', 'показать', 'что есть']):
            intent["type"] = "catalog"
        elif any(word in message_lower for word in ['помощь', 'помоги', 'как']):
            intent["type"] = "help"
        
        return intent

# Создаем глобальный экземпляр AI
yandex_ai = YandexAI()

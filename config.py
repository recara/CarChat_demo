import os
from dotenv import load_dotenv

load_dotenv()

# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

# Yandex Cloud Configuration
YANDEX_CLOUD_FOLDER_ID = os.getenv('YANDEX_CLOUD_FOLDER_ID', 'b1ga94okgf6e5d8edu0u')
YANDEX_CLOUD_API_KEY = os.getenv('YANDEX_CLOUD_API_KEY', 'AQVNxx-T0L_bEyP5acxW434rkunFLXC7wYTtUFeX')
YANDEX_CLOUD_MODEL = os.getenv('YANDEX_CLOUD_MODEL', 'gpt-oss-20b/latest')

# Bot Configuration
BOT_NAME = "Консультант по запчастям"
WELCOME_MESSAGE = """
🔧 Добро пожаловать в бот-консультант по автозапчастям!

Я помогу вам найти нужные детали для вашего автомобиля. 

Доступные команды:
/start - Начать работу с ботом
/search - Поиск запчастей
/help - Помощь
/catalog - Просмотр каталога

Просто напишите мне марку и модель вашего автомобиля, и я помогу найти подходящие запчасти!
"""

# XML Data Configuration
XML_FILE_PATH = "farpost-export-atcNew.xml"
DEMO_LIMIT = 100  # Ограничение для демо-версии

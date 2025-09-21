import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackQueryHandler, ContextTypes
from telegram.constants import ParseMode
import asyncio
from typing import List, Dict

from config import TELEGRAM_BOT_TOKEN, WELCOME_MESSAGE
from xml_parser import parser
from yandex_ai import yandex_ai

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

class PartsConsultantBot:
    def __init__(self):
        self.parser = parser
        self.ai = yandex_ai
        self.user_sessions = {}  # Хранение сессий пользователей
        
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик команды /start"""
        user_id = update.effective_user.id
        self.user_sessions[user_id] = {
            'state': 'main',
            'search_history': [],
            'current_brand': '',
            'current_model': ''
        }
        
        keyboard = [
            [InlineKeyboardButton("🔍 Поиск запчастей", callback_data="search")],
            [InlineKeyboardButton("📋 Каталог", callback_data="catalog")],
            [InlineKeyboardButton("ℹ️ Помощь", callback_data="help")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            WELCOME_MESSAGE,
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML
        )
    
    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик команды /help"""
        help_text = """
🔧 <b>Помощь по использованию бота</b>

<b>Основные команды:</b>
/start - Начать работу с ботом
/search - Поиск запчастей
/catalog - Просмотр каталога
/help - Эта справка

<b>Как искать запчасти:</b>
1. Напишите марку и модель автомобиля
2. Укажите тип нужной запчасти
3. Бот найдет подходящие варианты

<b>Примеры запросов:</b>
• "Нужен фильтр для Toyota Camry"
• "Ищу тормозные колодки для Honda Civic"
• "Показать запчасти для двигателя Nissan"

<b>Доступные марки:</b>
Toyota, Honda, Nissan, Mazda, Subaru, Mitsubishi, Suzuki, Isuzu, Daihatsu, Lexus, Infiniti, Acura
        """
        
        await update.message.reply_text(help_text, parse_mode=ParseMode.HTML)
    
    async def search_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик команды /search"""
        user_id = update.effective_user.id
        if user_id not in self.user_sessions:
            self.user_sessions[user_id] = {'state': 'search', 'search_history': []}
        else:
            self.user_sessions[user_id]['state'] = 'search'
        
        await update.message.reply_text(
            "🔍 <b>Поиск запчастей</b>\n\n"
            "Опишите, какую запчасть вы ищете:\n"
            "• Марка и модель автомобиля\n"
            "• Тип запчасти\n"
            "• Дополнительные характеристики\n\n"
            "Например: <i>Фильтр масляный для Toyota Camry 2015</i>",
            parse_mode=ParseMode.HTML
        )
    
    async def catalog_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик команды /catalog"""
        await self.show_catalog_menu(update, context)
    
    async def show_catalog_menu(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Показывает меню каталога"""
        brands = self.parser.get_available_brands()[:10]  # Показываем первые 10 марок
        groups = self.parser.get_available_groups()[:10]  # Показываем первые 10 групп
        
        keyboard = []
        
        # Кнопки марок
        for i in range(0, len(brands), 2):
            row = []
            for j in range(2):
                if i + j < len(brands):
                    brand = brands[i + j]
                    row.append(InlineKeyboardButton(f"🚗 {brand}", callback_data=f"brand_{brand}"))
            keyboard.append(row)
        
        # Кнопки групп
        for i in range(0, len(groups), 2):
            row = []
            for j in range(2):
                if i + j < len(groups):
                    group = groups[i + j]
                    row.append(InlineKeyboardButton(f"📦 {group}", callback_data=f"group_{group}"))
            keyboard.append(row)
        
        keyboard.append([InlineKeyboardButton("🔙 Назад", callback_data="main_menu")])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        text = "📋 <b>Каталог запчастей</b>\n\nВыберите марку автомобиля или группу запчастей:"
        
        if update.callback_query:
            await update.callback_query.edit_message_text(text, reply_markup=reply_markup, parse_mode=ParseMode.HTML)
        else:
            await update.message.reply_text(text, reply_markup=reply_markup, parse_mode=ParseMode.HTML)
    
    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик текстовых сообщений"""
        user_id = update.effective_user.id
        message_text = update.message.text
        
        # Инициализация сессии пользователя
        if user_id not in self.user_sessions:
            self.user_sessions[user_id] = {'state': 'main', 'search_history': []}
        
        # Анализ намерений пользователя с помощью AI
        intent = self.ai.analyze_user_intent(message_text)
        
        if intent["type"] == "search":
            await self.handle_search_request(update, context, message_text, intent)
        elif intent["type"] == "catalog":
            await self.show_catalog_menu(update, context)
        elif intent["type"] == "help":
            await self.help_command(update, context)
        else:
            # Генерируем ответ с помощью AI
            context_info = self._get_user_context(user_id)
            ai_response = self.ai.generate_response(message_text, context_info)
            await update.message.reply_text(ai_response)
    
    async def handle_search_request(self, update: Update, context: ContextTypes.DEFAULT_TYPE, message: str, intent: Dict):
        """Обрабатывает запрос на поиск запчастей"""
        user_id = update.effective_user.id
        
        # Поиск запчастей
        if intent["brand"]:
            parts = self.parser.get_parts_by_brand(intent["brand"], limit=5)
        elif intent["part_type"]:
            parts = self.parser.get_parts_by_group(intent["part_type"], limit=5)
        else:
            parts = self.parser.search_parts(message, limit=5)
        
        if parts:
            await self.send_parts_list(update, context, parts, message)
        else:
            # Если ничего не найдено, используем AI для уточнения
            ai_response = self.ai.generate_response(
                f"Не найдено запчастей по запросу: {message}. Помоги пользователю уточнить запрос.",
                "Пользователь ищет запчасти, но ничего не найдено. Предложи уточнить марку, модель или тип запчасти."
            )
            await update.message.reply_text(ai_response)
    
    async def send_parts_list(self, update: Update, context: ContextTypes.DEFAULT_TYPE, parts: List[Dict], query: str):
        """Отправляет список найденных запчастей"""
        if not parts:
            await update.message.reply_text("😔 К сожалению, по вашему запросу ничего не найдено.")
            return
        
        text = f"🔍 <b>Найдено запчастей по запросу:</b> <i>{query}</i>\n\n"
        
        for i, part in enumerate(parts[:5], 1):  # Показываем максимум 5 запчастей
            name = part.get('name', 'Не указано')
            price = part.get('price', '0')
            currency = part.get('currency', 'руб.')
            firm = part.get('firm', '')
            model = part.get('model', '')
            stock = part.get('stock', '0')
            presence = part.get('presence', '')
            
            text += f"<b>{i}. {name}</b>\n"
            text += f"💰 Цена: {price} {currency}\n"
            if firm:
                text += f"🚗 Автомобиль: {firm}"
                if model:
                    text += f" {model}"
                text += "\n"
            if presence:
                text += f"📦 Наличие: {presence}\n"
            if stock and stock != '0':
                text += f"📊 Количество: {stock} шт.\n"
            text += "\n"
        
        # Добавляем кнопки для действий
        keyboard = [
            [InlineKeyboardButton("🔍 Новый поиск", callback_data="search")],
            [InlineKeyboardButton("📋 Каталог", callback_data="catalog")],
            [InlineKeyboardButton("ℹ️ Помощь", callback_data="help")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(text, reply_markup=reply_markup, parse_mode=ParseMode.HTML)
    
    async def send_parts_list_callback(self, query, context: ContextTypes.DEFAULT_TYPE, parts: List[Dict], search_query: str):
        """Отправляет список найденных запчастей через callback query"""
        if not parts:
            await query.edit_message_text("😔 К сожалению, по вашему запросу ничего не найдено.")
            return
        
        text = f"🔍 <b>Найдено запчастей по запросу:</b> <i>{search_query}</i>\n\n"
        
        for i, part in enumerate(parts[:5], 1):  # Показываем максимум 5 запчастей
            name = part.get('name', 'Не указано')
            price = part.get('price', '0')
            currency = part.get('currency', 'руб.')
            firm = part.get('firm', '')
            model = part.get('model', '')
            stock = part.get('stock', '0')
            presence = part.get('presence', '')
            
            text += f"<b>{i}. {name}</b>\n"
            text += f"💰 Цена: {price} {currency}\n"
            if firm:
                text += f"🚗 Автомобиль: {firm}"
                if model:
                    text += f" {model}"
                text += "\n"
            if presence:
                text += f"📦 Наличие: {presence}\n"
            if stock and stock != '0':
                text += f"📊 Количество: {stock} шт.\n"
            text += "\n"
        
        # Добавляем кнопки для действий
        keyboard = [
            [InlineKeyboardButton("🔍 Новый поиск", callback_data="search")],
            [InlineKeyboardButton("📋 Каталог", callback_data="catalog")],
            [InlineKeyboardButton("ℹ️ Помощь", callback_data="help")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(text, reply_markup=reply_markup, parse_mode=ParseMode.HTML)
    
    async def start_command_callback(self, query, context: ContextTypes.DEFAULT_TYPE):
        """Callback версия команды /start"""
        user_id = query.from_user.id
        self.user_sessions[user_id] = {
            'state': 'main',
            'search_history': [],
            'current_brand': '',
            'current_model': ''
        }
        
        keyboard = [
            [InlineKeyboardButton("🔍 Поиск запчастей", callback_data="search")],
            [InlineKeyboardButton("📋 Каталог", callback_data="catalog")],
            [InlineKeyboardButton("ℹ️ Помощь", callback_data="help")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            WELCOME_MESSAGE,
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML
        )
    
    async def search_command_callback(self, query, context: ContextTypes.DEFAULT_TYPE):
        """Callback версия команды /search"""
        user_id = query.from_user.id
        if user_id not in self.user_sessions:
            self.user_sessions[user_id] = {'state': 'search', 'search_history': []}
        else:
            self.user_sessions[user_id]['state'] = 'search'
        
        await query.edit_message_text(
            "🔍 <b>Поиск запчастей</b>\n\n"
            "Опишите, какую запчасть вы ищете:\n"
            "• Марка и модель автомобиля\n"
            "• Тип запчасти\n"
            "• Дополнительные характеристики\n\n"
            "Например: <i>Фильтр масляный для Toyota Camry 2015</i>",
            parse_mode=ParseMode.HTML
        )
    
    async def help_command_callback(self, query, context: ContextTypes.DEFAULT_TYPE):
        """Callback версия команды /help"""
        help_text = """
🔧 <b>Помощь по использованию бота</b>

<b>Основные команды:</b>
/start - Начать работу с ботом
/search - Поиск запчастей
/catalog - Просмотр каталога
/help - Эта справка

<b>Как искать запчасти:</b>
1. Напишите марку и модель автомобиля
2. Укажите тип нужной запчасти
3. Бот найдет подходящие варианты

<b>Примеры запросов:</b>
• "Нужен фильтр для Toyota Camry"
• "Ищу тормозные колодки для Honda Civic"
• "Покажи запчасти для двигателя Nissan"

<b>Доступные марки:</b>
Toyota, Honda, Nissan, Mazda, Subaru, Mitsubishi, Suzuki, Isuzu, Daihatsu, Lexus, Infiniti, Acura
        """
        
        await query.edit_message_text(help_text, parse_mode=ParseMode.HTML)
    
    async def show_catalog_menu_callback(self, query, context: ContextTypes.DEFAULT_TYPE):
        """Callback версия показа каталога"""
        brands = self.parser.get_available_brands()[:10]  # Показываем первые 10 марок
        groups = self.parser.get_available_groups()[:10]  # Показываем первые 10 групп
        
        keyboard = []
        
        # Кнопки марок
        for i in range(0, len(brands), 2):
            row = []
            for j in range(2):
                if i + j < len(brands):
                    brand = brands[i + j]
                    row.append(InlineKeyboardButton(f"🚗 {brand}", callback_data=f"brand_{brand}"))
            keyboard.append(row)
        
        # Кнопки групп
        for i in range(0, len(groups), 2):
            row = []
            for j in range(2):
                if i + j < len(groups):
                    group = groups[i + j]
                    row.append(InlineKeyboardButton(f"📦 {group}", callback_data=f"group_{group}"))
            keyboard.append(row)
        
        keyboard.append([InlineKeyboardButton("🔙 Назад", callback_data="main_menu")])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        text = "📋 <b>Каталог запчастей</b>\n\nВыберите марку автомобиля или группу запчастей:"
        
        await query.edit_message_text(text, reply_markup=reply_markup, parse_mode=ParseMode.HTML)
    
    async def handle_callback_query(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик нажатий на кнопки"""
        query = update.callback_query
        await query.answer()
        
        data = query.data
        user_id = update.effective_user.id
        
        try:
            if data == "main_menu":
                await self.start_command_callback(query, context)
            elif data == "search":
                await self.search_command_callback(query, context)
            elif data == "catalog":
                await self.show_catalog_menu_callback(query, context)
            elif data == "help":
                await self.help_command_callback(query, context)
            elif data.startswith("brand_"):
                brand = data.replace("brand_", "")
                parts = self.parser.get_parts_by_brand(brand, limit=5)
                await self.send_parts_list_callback(query, context, parts, f"марка {brand}")
            elif data.startswith("group_"):
                group = data.replace("group_", "")
                parts = self.parser.get_parts_by_group(group, limit=5)
                await self.send_parts_list_callback(query, context, parts, f"группа {group}")
        except Exception as e:
            logger.error(f"Ошибка в callback_query: {e}")
            await query.edit_message_text("😔 Произошла ошибка. Попробуйте еще раз или воспользуйтесь командой /start")
    
    def _get_user_context(self, user_id: int) -> str:
        """Получает контекст пользователя для AI"""
        if user_id not in self.user_sessions:
            return ""
        
        session = self.user_sessions[user_id]
        context = f"Пользователь ищет запчасти. "
        
        if session.get('current_brand'):
            context += f"Марка: {session['current_brand']}. "
        if session.get('current_model'):
            context += f"Модель: {session['current_model']}. "
        
        if session.get('search_history'):
            context += f"История поиска: {', '.join(session['search_history'][-3:])}. "
        
        return context
    
    async def error_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик ошибок"""
        logger.error(f"Ошибка при обработке обновления: {context.error}")
        
        if update and update.effective_message:
            await update.effective_message.reply_text(
                "😔 Произошла ошибка. Попробуйте еще раз или воспользуйтесь командой /start"
            )

def main():
    """Основная функция запуска бота"""
    if not TELEGRAM_BOT_TOKEN:
        print("Ошибка: Не указан TELEGRAM_BOT_TOKEN в переменных окружения")
        return
    
    # Создаем экземпляр бота
    bot = PartsConsultantBot()
    
    # Создаем приложение
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    
    # Добавляем обработчики
    application.add_handler(CommandHandler("start", bot.start_command))
    application.add_handler(CommandHandler("help", bot.help_command))
    application.add_handler(CommandHandler("search", bot.search_command))
    application.add_handler(CommandHandler("catalog", bot.catalog_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, bot.handle_message))
    application.add_handler(CallbackQueryHandler(bot.handle_callback_query))
    
    # Обработчик ошибок
    application.add_error_handler(bot.error_handler)
    
    # Запускаем бота
    print("Бот запущен...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()


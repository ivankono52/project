import requests
from telebot import TeleBot
from telebot.types import Message
from smart_handbook.api_clients.wikipedia_client import get_summary


def register_handlers(bot: TeleBot):
    """
    Регистрирует все обработчики команд для бота.

    Args:
        bot: Экземпляр telebot.TeleBot.
    """

    @bot.message_handler(commands=['start'])
    def handle_start(message: Message):
        """Обработчик команды /start"""
        text = (
            "Привет! Я Умный Справочник. Чтобы получить определение, "
            "используйте команду /wiki <термин>. Например: /wiki Интеграл"
        )
        bot.send_message(message.chat.id, text)

    @bot.message_handler(commands=['help'])
    def handle_help(message: Message):
        """Обработчик команды /help"""
        text = (
            "Я могу найти краткое определение по любому термину из Wikipedia. "
            "Просто используйте команду /wiki <термин>.\n"
            "Пример: /wiki Эйлер"
        )
        bot.send_message(message.chat.id, text)

    @bot.message_handler(commands=['wiki'])
    def handle_wiki(message: Message):
        """Обработчик команды /wiki <термин>"""
        try:
            # Разделяем текст, чтобы найти аргументы
            # message.text: "/wiki Интеграл" -> parts: ["/wiki", "Интеграл"]
            parts = message.text.split(maxsplit=1)

            if len(parts) < 2:
                bot.send_message(
                    message.chat.id,
                    "Пожалуйста, укажите термин для поиска. Например: /wiki Интеграл"
                )
                return

            term = parts[1]

            # Вызов функции из первой части проекта
            summary = get_summary(term, lang="ru")

            if summary:
                bot.send_message(message.chat.id, summary)
            else:
                bot.send_message(
                    message.chat.id,
                    f"Термин '{term}' не найден в Wikipedia."
                )

        # Обработка исключений согласно ТЗ
        except requests.exceptions.RequestException:
            bot.send_message(
                message.chat.id,
                "Ошибка при обращении к сервису. Попробуйте позже."
            )
        except ValueError:
            bot.send_message(
                message.chat.id,
                "Ошибка при обращении к сервису. Попробуйте позже."
            )
        except Exception:
            bot.send_message(
                message.chat.id,
                "Ошибка при обращении к сервису. Попробуйте позже."
            )

    # Обработчик неизвестных команд (регистрируется последним)
    @bot.message_handler(func=lambda message: message.text.startswith('/'))
    def handle_unknown_command(message: Message):
        bot.send_message(
            message.chat.id,
            "Неизвестная команда. Используйте /wiki <термин>."
        )

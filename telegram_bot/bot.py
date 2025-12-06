import os
import telebot
from dotenv import load_dotenv
from pathlib import Path
from telebot import apihelper
from telegram_bot.handlers.command_handlers import register_handlers


def main() -> None:
    """
    Запускает Telegram-бота.
    """
    # 1. Загрузка .env файла
    # Ищем файл .env на уровень выше от текущего файла (в корне проекта)
    env_path = Path(__file__).resolve().parents[1] / ".env"
    load_dotenv(env_path)

    # 2. Получение токена
    token = os.getenv("TG_BOT_TOKEN")

    # 3. Проверка токена
    if not token:
        print("Ошибка: Токен Telegram-бота не найден. Установите переменную окружения TG_BOT_TOKEN.")
        return

    # 4. Создание бота
    try:
        bot = telebot.TeleBot(token)

        # 5. Регистрация обработчиков
        register_handlers(bot)

        # Проверка соединения (необязательно по ТЗ, но полезно для вызова apihelper исключения сразу)
        bot.get_me()

        # 6. Запуск бота
        print("Бот запущен. Ожидание команд...")
        bot.polling(non_stop=True)

    # 7. Обработка ошибок
    except apihelper.ApiException as e:
        print(f"Ошибка: Неверный токен Telegram-бота: {e}")
    except Exception as e:
        print(f"Произошла непредвиденная ошибка: {e}")


if __name__ == "__main__":
    main()

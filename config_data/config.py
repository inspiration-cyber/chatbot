import os
from dotenv import load_dotenv, find_dotenv

if not find_dotenv():
    exit("Переменные окружения не загружены т.к отсутствует файл .env")
else:
    load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
DB_PASS = os.getenv("POSTGRES_PASSWORD")
DEFAULT_COMMANDS = [
    ("start", "Запустить бота"),
    ("help", "Вывести справку"),
]
DATE_FORMAT = "%d.%m.%Y"

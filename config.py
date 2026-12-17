import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not TELEGRAM_BOT_TOKEN:
    raise ValueError("Ошибка: TELEGRAM_BOT_TOKEN не установлен в .env")
if not MISTRAL_API_KEY:
    raise ValueError("Ошибка: MISTRAL_API_KEY не установлен в .env")
if not OPENAI_API_KEY:
    raise ValueError("Ошибка: OPENAI_API_KEY не установлен в .env")

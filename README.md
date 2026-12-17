# Telegram Message Analyst (`@Message_Analyst_Bot`)

Асинхронный Telegram-бот для расшифровки голосовых сообщений, краткой выжимки сути и выделения списка задач (To-Do).

## Возможности
- Приём голосовых сообщений (`.ogg`) в Telegram (`aiogram 3.15`)
- Транскрибация речи в текст через **OpenAI Whisper API** (`whisper-1`, `language="ru"`)
- Анализ текста через **Mistral API** (`mistral-large-latest`):
  1. Краткая выжимка сути (1–2 предложения)
  2. Нумерованный список конкретных задач (To-Do)
- Автоматическая очистка временных аудиофайлов после обработки
- Готовая упаковка для запуска в Docker (`Dockerfile`, `docker-compose.yml`)

## Быстрый старт

1. Скопируйте `.env.example` в `.env` и заполните ключи (`TELEGRAM_BOT_TOKEN`, `OPENAI_API_KEY`, `MISTRAL_API_KEY`).
2. Запустите через Docker Compose:
   ```bash
   docker compose up -d --build
   ```
   Или локально:
   ```bash
   pip install -r requirements.txt
   python bot.py
   ```

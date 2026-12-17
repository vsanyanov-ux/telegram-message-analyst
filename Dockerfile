FROM python:3.11-slim

WORKDIR /app

# Устанавливаем ffmpeg, так как он может понадобиться некоторым внутренним процессам Whisper или aiogram для работы с аудио
RUN apt-get update && apt-get install -y ffmpeg && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Команда для запуска бота
CMD ["python", "bot.py"]

import asyncio
import os
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import Command

from config import TELEGRAM_BOT_TOKEN
from audio_processor import transcribe_audio
from mistral_service import analyze_text

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher()

# Создаем папку для временных файлов, если её нет
DOWNLOADS_DIR = "downloads"
os.makedirs(DOWNLOADS_DIR, exist_ok=True)

@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        "Привет! Я твой бизнес-ассистент. 👔\n\n"
        "Просто перешли мне любое голосовое сообщение (свое или от клиента), и я:\n"
        "1️⃣ Расшифрую его в текст.\n"
        "2️⃣ Сделаю выжимку.\n"
        "3️⃣ Выпишу конкретные задачи (To-Do)."
    )

@dp.message(F.voice)
async def handle_voice(message: Message):
    status_msg = await message.answer("⏳ Скачиваю аудиосообщение...")
    file_path = f"{DOWNLOADS_DIR}/{message.voice.file_id}.ogg"
    
    try:
        # 1. Скачиваем файл
        file = await bot.get_file(message.voice.file_id)
        await bot.download_file(file.file_path, file_path)
        
        # 2. Транскрибация через Whisper API
        await status_msg.edit_text("🎧 Перевожу голос в текст (Whisper)...")
        transcription = await transcribe_audio(file_path)
        
        # 3. Анализ в Mistral
        await status_msg.edit_text("🧠 Анализирую суть и ищу задачи (Mistral)...")
        analysis_result = await analyze_text(transcription)
        
        # 4. Формируем финальный ответ
        final_text = f"🗣 **Оригинал (Транскрипция):**\n_{transcription}_\n\n{analysis_result}"
        
        # Отправляем ответ. Parse mode устанавливаем в Markdown.
        # В aiogram 3 рекомендуется использовать форматирование MarkdownV2, но для простоты текста от Mistral оставим обычный или пустой, чтобы не было ошибок экранирования.
        await status_msg.edit_text(final_text)
        
    except Exception as e:
        logging.error(f"Error handling voice: {e}")
        await status_msg.edit_text(f"❌ Произошла ошибка: {str(e)}")
    finally:
        # Очищаем временный файл, чтобы не засорять сервер
        if os.path.exists(file_path):
            os.remove(file_path)

async def main():
    logging.info("Бот запущен и готов к работе!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

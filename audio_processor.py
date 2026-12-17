import os
from openai import AsyncOpenAI
from config import OPENAI_API_KEY

client = AsyncOpenAI(api_key=OPENAI_API_KEY)

async def transcribe_audio(file_path: str) -> str:
    """Отправляет аудиофайл в Whisper API и возвращает расшифрованный текст."""
    with open(file_path, "rb") as audio_file:
        transcription = await client.audio.transcriptions.create(
            model="whisper-1", 
            file=audio_file,
            language="ru" # Принудительно ставим русский для лучшего качества, можно убрать для мультиязычности
        )
    return transcription.text

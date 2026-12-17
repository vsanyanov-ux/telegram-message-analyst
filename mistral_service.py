from mistralai import Mistral
from config import MISTRAL_API_KEY

client = Mistral(api_key=MISTRAL_API_KEY)

SYSTEM_PROMPT = """Ты — профессиональный бизнес-ассистент. 
Тебе прислали расшифровку голосового сообщения предпринимателя.
Твоя задача:
1. Сделать ОЧЕНЬ краткую выжимку сути аудио (1-2 предложения).
2. Вывести конкретный нумерованный список задач (To-Do), если они есть в тексте. Если задач нет, так и скажи.

Пиши четко, вежливо и по делу. Используй эмодзи для красивого визуального оформления.
"""

async def analyze_text(text: str) -> str:
    """Анализирует текст транскрипции с помощью Mistral API."""
    response = await client.chat.complete_async(
        model="mistral-large-latest", # Можно заменить на mistral-small-latest для дешевизны
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text}
        ]
    )
    return response.choices[0].message.content

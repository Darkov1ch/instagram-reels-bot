import asyncio
import os
import glob

from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import CommandStart

import yt_dlp

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Надішли Instagram Reel 😎")


@dp.message(F.text)
async def download_video(message: Message):
    url = message.text.strip()

    if not url.startswith("http"):
        await message.answer("Надішли саме посилання на Instagram Reel 🙂")
        return

    await message.answer("Завантажую відео...")

    os.makedirs("downloads", exist_ok=True)

    ydl_opts = {
        "outtmpl": "downloads/%(id)s.%(ext)s",
        "format": "best[ext=mp4]/best",
        "noplaylist": True,
        "quiet": False,
    }

    try:
        before = set(glob.glob("downloads/*"))

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        after = set(glob.glob("downloads/*"))
        new_files = list(after - before)

        if not new_files:
            await message.answer("Не вдалося знайти завантажене відео.")
            return

        video_file = new_files[0]
        video = FSInputFile(video_file)

        await message.answer_video(video)

    except Exception as e:
        await message.answer(f"Помилка: {e}")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
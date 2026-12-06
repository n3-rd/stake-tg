"""Apply assets/avatar.png as the bot's profile photo."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aiogram import Bot  # noqa: E402
from aiogram.types import FSInputFile, InputProfilePhotoStatic  # noqa: E402

from bot.settings import Settings  # noqa: E402


async def main() -> None:
    settings = Settings.from_env()
    bot = Bot(settings.bot_token)
    try:
        ok = await bot.set_my_profile_photo(
            InputProfilePhotoStatic(photo=FSInputFile(settings.banner_path.parent / "avatar.png"))
        )
        print("Profile photo updated:", ok)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())

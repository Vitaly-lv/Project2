import asyncio
import logging

from handlers import common, consultation, quiz, start
from loader import bot, dp


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )

    dp.include_router(start.router)
    dp.include_router(quiz.router)
    dp.include_router(consultation.router)
    dp.include_router(common.router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

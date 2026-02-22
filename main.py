from loader import dp, bot
from routers.commands import commands_router
from fastapi import FastAPi
dp.include_router(commands_router)


async def main():
    from utils.set_bot_commands import set_default_commands
    await set_default_commands(bot)
    await dp.start_polling(bot)

# Запуск бота
if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

app = FastAPi()

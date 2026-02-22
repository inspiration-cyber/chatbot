from aiogram.types import BotCommand
from config_data.config import DEFAULT_COMMANDS


async def set_default_commands(bot):
    await bot.set_my_commands(
        [BotCommand(command=cmd[0], description=cmd[1])
            for cmd in DEFAULT_COMMANDS]
    )

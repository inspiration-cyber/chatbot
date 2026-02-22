from loader import dp
from aiogram.filters import Command
from aiogram import types, Router, F
from aiogram.enums import ParseMode

from keyboards.main_menu import get_main_keyboard

# из-за особенностей форматирования MarkdownV2 некоторые символы в тексте необходимо экранировать обратным слэшем

commands = [
    "/start \- Начать диалог",
    "/help \- получить справку",
    "/add\_task \- добавить задачу",
    "/new\_subscription \- добавить подписку",
    "/tasks \-\ показать активные задачи",
    "/subscriptions \- показать имеющиеся подписки",
    "/complete\_task [ID] \- Отметить задачу выполненной\n"
]

help_router = Router()
dp.include_router(help_router)


# обработки команды /help
@help_router.message(Command('help'))
async def cmd_help(message: types.Message):
    await message.answer(text="📝*Список команд:*\n\n" + "\n".join(commands),
                         reply_markup=get_main_keyboard(),
                         parse_mode=ParseMode.MARKDOWN_V2)


# обработки команды Помощь через кнопку меню
@help_router.message(F.text == "Помощь")
async def help_button(message: types.Message):
    await cmd_help(message)

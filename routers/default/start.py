from email.policy import default

from aiogram import types, Router, F
from aiogram.enums import ParseMode
from aiogram.filters import Command

from loader import dp
from keyboards.main_menu import get_main_keyboard
from models.PeeweeModels import User

start_router = Router()
dp.include_router(start_router)


@start_router.message(Command('start'))
async def send_welcome(message: types.Message):
    """
    В этом хэндлере получаем все параметры модели User для нового пользователя. Приветствуем его, а также сообщаем
    для каких задач создан наш бот.
    Уже существующего пользователя коротко приветствуем.

    :param message: Message
    :return: None
    """
    user_id = message.from_user.id
    username = message.from_user.username
    first_name = message.from_user.first_name
    last_name = message.from_user.last_name

    # try:
    user, created = User.get_or_create(
        user_id=user_id,
        defaults={
            "username": username,
            "first_name": first_name,
            "last_name": last_name
            }
        )
        # User.create(
        #     user_id=user_id,
        #     username=username,
        #     first_name=first_name,
        #     last_name=last_name
        # )
    if created:
        welcome_text = (f"👋 *Добро пожаловать в Менеджер Задач!*\n\n"
                        f"Я помогу вам не забыть о запланированных событиях и подписках \n\n"
                        f"Вот что я умею:\n"
                        "• Создавать задачи с напоминаниями\n"
                        "• Отслеживать регулярные платежи\n"
                        "• Показывать запланированные события\n\n"
                        "📝 Используйте /help, чтобы увидеть все команды")
        await message.answer(text=welcome_text,
                             reply_markup=get_main_keyboard(),
                             parse_mode=ParseMode.MARKDOWN_V2)
    else:
        await message.answer(f'Рад Вас снова видеть, {first_name}')
    # except IntegrityError:
    #     await message.answer(f'Рад Вас снова видеть, {username}')


@start_router.message(F.text == "Старт")
async def start_button(message: types.Message):
    await send_welcome(message)



from aiogram import Router,types, F
from aiogram.filters import Command

subscription_router = Router()


@subscription_router.message(Command('new_subscription'))
async def add_task_handler(message: types.Message):
    await message.answer('Введите название подписки')


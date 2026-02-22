# from aiogram import types
# from aiogram.filters import CommandStart
# from loader import dp
#
#
# @dp.message(CommandStart())
# async def echo_all(message: types.Message):
#     await message.reply(f"Привет {message.from_user.username} \n я Эхо бот. Отправь мне любое сообщение")
#
#
# @dp.message()
# async def echo(message: types.Message):
#     await message.answer(message.text)
#
#

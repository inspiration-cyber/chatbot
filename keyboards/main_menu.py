from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def get_main_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='Старт'), KeyboardButton(text='Помощь')],
            [KeyboardButton(text='Добавить задачу'), KeyboardButton(text='Мои задачи')]
        ],
        resize_keyboard=True,
        one_time_keyboard=False,
        input_field_placeholder='Выберете действие'
    )

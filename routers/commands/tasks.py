import datetime

from aiogram import Router, types, F
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from models.PeeweeModels import User
from states.add_task import TaskStates, SubscriptionStates
from config_data.config import DATE_FORMAT
from datetime import datetime

tasks_router = Router()


@tasks_router.message(Command('add_task'))
async def handle_new_task(message: types.Message, state: FSMContext):
    # Начнем с проверки регистрации. В случае, если пользователь сразу решил добавить задачу до команды start
    user_id = message.from_user.id
    if User.get_or_none(User.user_id == user_id) is None:
        await message.answer('Вы еще не прошли регистрацию. Пожалуйста, начните с команды /start')
        return

    await state.set_state(TaskStates.title)
    await message.answer('Введите название задачи')


@tasks_router.message(F.text.casefold() == "добавить задачу")
async def add_task_button(message: types.Message, state: FSMContext):
    await handle_new_task(message, state)


@tasks_router.message(TaskStates.title)
async def title_processing(message: types.Message, state: FSMContext):
    await state.update_data(title=message.text)
    await state.set_state(TaskStates.due_date)
    await message.answer('Отлично. Теперь укажите дату начала выполнение в формате ДД.ММ.ГГ')


@tasks_router.message(TaskStates.due_date)
async def date_processing(message: types.Message, state: FSMContext):
    due_date_string = message.text
    try:
        due_date = datetime.strptime(due_date_string, DATE_FORMAT)
    except ValueError:
        await message.answer('Неверный ввод. Введите дату в формате ДД.ММ.ГГ')
        return

    await state.update_data(due_date=due_date)

    await message.answer(f'Задача {data['title']} успешно добавлена')




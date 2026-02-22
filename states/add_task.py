from aiogram.fsm.state import State, StatesGroup

class TaskStates(StatesGroup):
    title = State()
    due_date = State()
    task_make_done = State()


class SubscriptionStates(StatesGroup):
    title = State()
    date_of_payment = State()

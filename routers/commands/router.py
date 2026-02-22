from aiogram import Router, F
from .tasks import tasks_router
from .subscriptions import subscription_router

commands_router = Router()  # Главный роутер для группы команд

commands_router.include_routers(tasks_router, subscription_router)

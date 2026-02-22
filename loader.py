from aiogram import Bot, Dispatcher
from config_data.config import BOT_TOKEN
from redis.asyncio import Redis


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

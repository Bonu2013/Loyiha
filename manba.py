from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage


TOKEN = "8706687484:AAEqeCpDTtNnQ1IJANxl5HO1TAROcfIW7Wk" 

bot = Bot(token=TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)
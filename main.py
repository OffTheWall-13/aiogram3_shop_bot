import asyncio
from aiogram import Bot, Dispatcher
import os
from dotenv import load_dotenv
from app.handlers import router
from admin.admin_handlers import admin_route
from app.product_handlers import menu_route
from app.order_handler import order_router

load_dotenv()

async def main():
    token = os.getenv('TOKEN')
    bot = Bot(token)
    dp = Dispatcher()
    dp.include_router(router)
    dp.include_router(admin_route)
    dp.include_router(menu_route)
    dp.include_router(order_router)

    await dp.start_polling(bot)




if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Бот завершил работу')


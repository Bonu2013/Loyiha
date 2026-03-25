import asyncio
from manba import bot, dp
from handlers import start, shop, sotib_olish

async def main():
  
    dp.include_routers(
        start.router,
        shop.router,
        sotib_olish.router
    )
    
    print("Bot is start...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

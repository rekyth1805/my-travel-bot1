import asyncio
import logging
import os  # Serverdagi o'zgaruvchilarni o'qish uchun kerak
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder

# --- DIQQAT: TOKENNI KOD ICHIDA QOLDIRMANG ---
API_TOKEN = os.getenv('BOT_TOKEN') # Railway-dagi Variables'dan oladi
ADMIN_ID = 6467554993 # Bu raqam qolaversa ham bo'ladi

logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# ... (Siz yozgan qolgan barcha funksiyalar va handlerlar o'zgarishsiz qoladi) ...

class OrderTour(StatesGroup):
    waiting_for_name = State()
    waiting_for_phone = State()
    waiting_for_people_count = State()

def main_menu():
    builder = InlineKeyboardBuilder()
    builder.row(types.InlineKeyboardButton(text="🌍 Tur paketlarni ko'rish", callback_data="list_tours"))
    builder.row(types.InlineKeyboardButton(text="📍 Manzilimiz", callback_data="send_location"))
    builder.row(types.InlineKeyboardButton(text="ℹ️ Biz haqimizda", callback_data="about_us"))
    return builder.as_markup()

def tours_menu():
    countries = [
        ("🇹🇷 Turkiya", "tur_turkey"), ("🇦🇪 Dubay", "tur_dubai"),
        ("🇪🇬 Misr", "tur_egypt"), ("🇲🇻 Maldiv", "tur_maldives"),
        ("🇻🇳 Vietnam", "tur_vietnam")
    ]
    builder = InlineKeyboardBuilder()
    for text, callback in countries:
        builder.row(types.InlineKeyboardButton(text=text, callback_data=callback))
    builder.row(types.InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back_to_main"))
    return builder.as_markup()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        f"Assalomu alaykum, {message.from_user.full_name}! 👋\n"
        "Aset Travel agentligiga xush kelibsiz! Sayohatni biz bilan boshlang.",
        reply_markup=main_menu()
    )

# ... (Qolgan barcha handlerlaringizni shu yerga qo'shing) ...
# (Callback handlers, Booking handlers va h.k.)

# BU QISM MUHIM: Railway logs uchun main() funksiyasi
async def main():
    if not API_TOKEN:
        print("XATO: BOT_TOKEN topilmadi! Railway Variables-ni tekshiring.")
        return
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

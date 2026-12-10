import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

TOKEN = "9210886564:AAECPe-kZAJKwUtxoNKey0vVs_F6Lt9SWbQ"
CHANNEL_ID = "@grgle"  # юзернейм канала с @
CHANNEL_URL = "https://t.me/grgle"
GAME_URL = "https://github.io/phonezzz/"

bot = Bot(token=TOKEN)
dp = Dispatcher()

async def is_subscribed(user_id: int) -> bool:
    try:
        member = await bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        return member.status in ("member", "administrator", "creator")
    except Exception:
        return False

def play_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📱 Играть в Phonezzz", web_app=WebAppInfo(url=GAME_URL))],
        [InlineKeyboardButton(text="📢 Наш канал с промокодами", url=CHANNEL_URL)]
    ])

def sub_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📢 Подписаться на канал", url=CHANNEL_URL)],
        [InlineKeyboardButton(text="✅ Я подписался", callback_data="check_sub")]
    ])

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    if await is_subscribed(message.from_user.id):
        await message.answer(
            "Добро пожаловать в **Phonezzz**! 🔥\n\n"
            "Тапай по смартфонам, следи за зарядом и нагревом, открывай флагманы и торгуй на рынке с другими игроками.",
            reply_markup=play_keyboard(),
            parse_mode="Markdown"
        )
    else:
        await message.answer(
            "Привет! Чтобы запустить **Phonezzz**, сначала подпишись на наш официальный канал — там выходят обновления и секретные промокоды 👇",
            reply_markup=sub_keyboard(),
            parse_mode="Markdown"
        )

@dp.callback_query(F.data == "check_sub")
async def check_sub_callback(callback: types.CallbackQuery):
    if await is_subscribed(callback.from_user.id):
        await callback.message.edit_text(
            "Подписка подтверждена! Добро пожаловать в **Phonezzz** 🔥",
            reply_markup=play_keyboard(),
            parse_mode="Markdown"
        )
    else:
        await callback.answer("❌ Ты еще не подписался на канал!", show_alert=True)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
    
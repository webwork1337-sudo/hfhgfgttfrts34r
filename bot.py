import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

# ТВОИ ДАННЫЕ
API_TOKEN = '8614746587:AAG8D7vfdql86UZF1W-vF3qyn8k2fxplZko'
ADMIN_ID = -1003900469099  

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start_cmd(message: types.Message):
    session_id = message.get_args()
    user = message.from_user
    
    # Сразу шлем админу, кто зашел в бота
    info = (f"👤 **ЮЗЕР ЗАШЕЛ В БОТА**\n"
            f"ID Сессии: `#{session_id}`\n"
            f"TG ID: `{user.id}`\n"
            f"Username: @{user.username}\n"
            f"Имя: {user.full_name}")
    await bot.send_message(ADMIN_ID, info, parse_mode="Markdown")

    # Просим номер телефона
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    button = types.KeyboardButton("✅ Подтвердить номер телефона", request_contact=True)
    markup.add(button)
    
    await message.answer("⚠️ **Внимание!**\nДля завершения верификации и доступа к контенту, подтвердите свой номер телефона, нажав кнопку ниже.", 
                         reply_markup=markup, parse_mode="Markdown")

@dp.message_handler(content_types=['contact'])
async def get_contact(message: types.Message):
    contact = message.contact
    if contact.user_id != message.from_user.id:
        await message.answer("❌ Ошибка: Отправьте свой контакт!")
        return

    # Шлем номер админу
    log = (f"📱 **ПОЛУЧЕН НОМЕР!**\n"
           f"От: @{message.from_user.username}\n"
           f"Номер: `+{contact.phone_number}`")
    await bot.send_message(ADMIN_ID, log, parse_mode="Markdown")
    
    await message.answer("✅ Верификация успешно завершена!", reply_markup=types.ReplyKeyboardRemove())

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
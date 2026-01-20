from aiogram import Dispatcher, Bot, types, F
import asyncio
import wikipedia
from aiogram.filters import command, CommandStart
from aiogram.types import ReplyKeyboardMarkup,KeyboardButton, InlineKeyboardMarkup,InlineKeyboardButton
from aiogram.types import Message, CallbackQuery

bot=Bot(token='8303039053:AAFgRmE1QEp-x16CRQz23jXe_gsrAD_oDqc')
dp=Dispatcher()

language=InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='Uzbek tili',callback_data='uz'),
            InlineKeyboardButton(text='English',callback_data='en'),
            InlineKeyboardButton(text='Русский',callback_data='ru')
        ]
    ]
)

@dp.message(CommandStart())
async def start_handler(msg:Message):
    await msg.answer(f"Assalomu aleykum {msg.from_user.full_name} Wikipedia botga xush kelibsiz")
    await msg.answer("Qaysi tilda ma'lumot yuborilsin?", reply_markup=language)

@dp.callback_query(F.data=='uz')
async def lang(call:CallbackQuery):
    wikipedia.set_lang('uz')
    await call.message.answer('Uzbek tili tanlandi!')
    await call.message.answer("Qaysi mavzuda ma'lumot kerak")
    await call.answer()

@dp.callback_query(F.data=='en')
async def lang(call:CallbackQuery):
    wikipedia.set_lang('en')
    await call.message.answer('English language selected')
    await call.message.answer("What topic do you need information on?")
    await call.answer()



@dp.callback_query(F.data=='ru')
async def lang(call:CallbackQuery):
    wikipedia.set_lang('ru')
    await call.message.answer("Выбран русский язык")
    await call.message.answer("По какой теме вам нужна информация?")
    await call.answer()


@dp.message(F.text)
async def informatin(msg:Message):
    try:
        data=wikipedia.summary(msg.text)
        await msg.answer(data)
    except wikipedia.PageError:
        await msg.answer("Sahifa topilmadi\nСтраница не найдена\nPage not found")

@dp.message()
async def error(msg:Message):
    await msg.answer("Faqat text yuboring")

async def main():
    print('Bot is start...')
    await dp.start_polling(bot)

if __name__=='__main__':
    asyncio.run(main())

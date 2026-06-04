from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from database.base import select_by_id, register_user, insert_into_card
from app.reply import send_contact, buttons_main_menu


router = Router()


@router.message(Command('start', 'about', 'support'))
async def command_start(message: Message):
    if message.text == '/start':
        await message.answer(f'Здравствуйте, {message.from_user.first_name}.\nДобро пожаловать в ShopBot! Я помогу купить технику, которая вам нужна')
        await user_authentication(message)
    elif message.text == '/about':
        await message.answer('ShopBot - это удобный бот для покупки техники. Вы можете просматривать каталог товаров, добавлять их в корзину и оформлять заказы прямо через бота. Если у вас есть вопросы, не стесняйтесь обращаться к нам, используя команду /support')
    elif message.text == '/support':
        await message.answer('Если у вас возникли вопросы или проблемы, пожалуйста, свяжитесь с нашей службой поддержки в телеграме: \n\nhttps://t.me/errors_not_found_404')

async def user_authentication(message: Message):
    chat_id = message.from_user.id
    user = select_by_id(chat_id)
    if user:
        await message.answer('Авторизация прошла успешно')
        await show_main_menu(message)
    else:
        await message.answer('Зарегистрируйтесь. Нажмите на кнопку поделиться контактом', reply_markup=send_contact)


@router.message(F.contact)
async def finish_authentication(message: Message):
    chat_id = message.from_user.id
    full_name = message.from_user.full_name
    try:
        username = '@'+message.from_user.username
    except:
        username = 'null'
    phone = message.contact.phone_number
    register_user(full_name, chat_id, phone, username)
    await create_card_user(message)
    await message.answer('Регистрация прошла успешно')
    await show_main_menu(message)

async def create_card_user(message: Message):
    chat_id = message.chat.id
    try:
        insert_into_card(chat_id)
    except:
        pass


async def show_main_menu(message: Message):
    await message.answer('Выберите пункт', reply_markup=buttons_main_menu)




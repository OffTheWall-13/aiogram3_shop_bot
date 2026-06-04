from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery
import os
from dotenv import load_dotenv
from database.base import *
from app.reply import generate_count_product

load_dotenv()
token = os.getenv('TOKEN')

bot = Bot(token)

order_router = Router()


@order_router.callback_query(lambda call: 'plus' in call.data)
async def add_product_card(call: CallbackQuery):
    chat_id = call.message.chat.id
    _, quantity, product_id = call.data.split('_')
    quantity, product_id = int(quantity), int(product_id)
    quantity += 1

    product = get_detail_product_by_id(product_id)
    card_id = get_user_card_id(chat_id)
    await call.message.edit_caption(caption=f'''
Название: {product[2]}
Цена: {product[3]}
Характеристики: 
{product[4]}''', reply_markup=generate_count_product(product_id=product_id, cat_id=product[1], card_id=card_id,
                                                     product_name=product[2], q=quantity))


@order_router.callback_query(lambda call: 'minus' in call.data)
async def minus_product_card(call: CallbackQuery):
    chat_id = call.message.chat.id
    _, quantity, product_id = call.data.split('_')
    quantity, product_id = int(quantity), int(product_id)
    if quantity <= 1:
        await bot.answer_callback_query(call.id, 'Нельзя купить меньше 1 🙄')
    else:
        quantity -= 1

    product = get_detail_product_by_id(product_id)
    card_id = get_user_card_id(chat_id)

    await call.message.edit_caption(caption=f'''
Название: {product[2]}
Цена: {product[3]}
Характеристики: 
{product[4]}''', reply_markup=generate_count_product(product_id=product_id, cat_id=product[1], card_id=card_id,
                                                     product_name=product[2], q=quantity))

@order_router.callback_query(lambda call: 'addToCard' in call.data)
async def add_prod_to_card_products(call: CallbackQuery):
    tg_id = call.message.chat.id
    _, product_id, quantity = call.data.split('_')
    product_id, quantity = int(product_id), int(quantity)
    product = get_detail_product_by_id(product_id)
    card_id = get_user_card_id(tg_id)
    final_price = product[3] * quantity
    product_name = product[2]

    print(card_id, product_name, quantity, final_price)

    if insert_or_upgrade_card_products(card_id, product_name, quantity, int(final_price)):
        await bot.answer_callback_query(call.id, 'Товар был добавлен в корзину')
    else:
        await bot.answer_callback_query(call.id, 'Количество товара было изменено')


@order_router.message(F.text == 'Корзина 🛒')
async def show_card(message: Message):
    chat_id = message.chat.id
    card_id = get_user_card_id(chat_id)

    users_products = get_users_products(card_id)
    total_price = 0
    for prod in users_products:
        total_price += prod[2]
        text = f'''Название: {prod[0]}
Количество {prod[0]}: {prod[1]}
Цена за 1: {int(prod[2] / prod[1])}
Общая сумма к оплате: {total_price}'''
        print(text)


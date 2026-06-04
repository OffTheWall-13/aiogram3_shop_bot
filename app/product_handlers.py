from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery, FSInputFile
import os
from dotenv import load_dotenv
from app.reply import category_btn, products_by_cat_id_btn, generate_count_product
from database.base import get_products_by_cat_id, get_detail_product_by_id, get_user_card_id

load_dotenv()
token = os.getenv('TOKEN')

bot = Bot(token)

menu_route = Router()


@menu_route.message(F.text == 'Начать покупки 💲')
async def make_order(message: Message):
    chat_id = message.chat.id
    msg_id = message.message_id
    await bot.delete_message(chat_id, msg_id)
    await message.answer('Выберите бренд: ', reply_markup=category_btn())


@menu_route.callback_query(lambda call: 'Category' in call.data)
async def show_products(call: CallbackQuery):
    cat_id = call.data.split('_')[-1]
    products = get_products_by_cat_id(cat_id)
    if products:
        await call.message.answer('Выберите товар: ', reply_markup=products_by_cat_id_btn(cat_id))
    else:
        await bot.answer_callback_query(call.id, 'Нет товаров данной категории')


@menu_route.callback_query(lambda call: 'MAIN' in call.data)
async def back_to_categories(call: CallbackQuery):
    await call.message.edit_text('Выберите бренд: ', reply_markup=category_btn())


@menu_route.callback_query(lambda call: 'PROD' in call.data)
async def show_detail_product(call: CallbackQuery):
    product_id = call.data.split('_')[-1]
    msg_id = call.message.message_id
    chat_id = call.message.chat.id
    await bot.delete_message(chat_id, msg_id)
    product = get_detail_product_by_id(product_id)
    card_id = get_user_card_id(chat_id)

    quantity = 0
    image = FSInputFile(path=product[-1])
    await call.message.answer_photo(image, caption=f'''
Название: {product[2]}
Цена: {product[3]}
Характеристики: 
{product[4]}''', reply_markup=generate_count_product(product_id=product_id, cat_id=product[1], card_id=card_id,
                                                     product_name=product[2], q=quantity))


@menu_route.callback_query(lambda call: 'BackTo' in call.data)
async def return_to_products(call: CallbackQuery):
    cat_id = call.data.split('_')[-1]
    msg_id = call.message.message_id
    chat_id = call.message.chat.id
    await bot.delete_message(chat_id, msg_id)
    await call.message.answer('Выберите товар:', reply_markup=products_by_cat_id_btn(cat_id))
    





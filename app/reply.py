from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from database.base import get_all_categories, get_products_id_name_by_category, get_quantity

send_contact = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='Поделиться контактом', request_contact=True)]],
                                   resize_keyboard=True)

buttons_main_menu = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='История 🗒️'), KeyboardButton(text='Настройки ⚙'), KeyboardButton(text='Корзина 🛒')],
    [KeyboardButton(text='Начать покупки 💲')]
], resize_keyboard=True)


def category_btn():
    categories = get_all_categories()
    cat_btns = []
    row = []

    for cat_id, cat_name in categories:
        row.append(InlineKeyboardButton(text=cat_name, callback_data=f'Category_{cat_id}'))
        if len(row) == 2:  # Делаем по 2 кнопки в одной строке
            cat_btns.append(row)
            row = []

    if row:  # Добавляем оставшуюся кнопку, если она одна
        cat_btns.append(row)

    return InlineKeyboardMarkup(inline_keyboard=cat_btns)


def products_by_cat_id_btn(cat_id):
    products = get_products_id_name_by_category(cat_id)
    btn_list = [[InlineKeyboardButton(text=product_name, callback_data=f'PROD_{product_id}')]
                for product_id, product_name in products]
    btn_list.append([InlineKeyboardButton(text='Назад 🔙', callback_data='MAIN')])
    markup = InlineKeyboardMarkup(inline_keyboard=btn_list)
    return markup


def generate_count_product(product_id, cat_id, card_id, product_name='', q=0):
    try:
        quantity = get_quantity(card_id, product_name)
    except:
        quantity = q

    btn = [
        [InlineKeyboardButton(text='➖', callback_data=f'minus_{quantity}_{product_id}'),
         InlineKeyboardButton(text=f'{quantity}', callback_data='count'),
         InlineKeyboardButton(text='➕', callback_data=f'plus_{quantity}_{product_id}')],
        [InlineKeyboardButton(text='Добавить в корзину 🛒', callback_data=f'addToCard_{product_id}_{quantity}')],
        [InlineKeyboardButton(text='Назад 🔙', callback_data=f'BackTo_{cat_id}')]
    ]
    markup = InlineKeyboardMarkup(inline_keyboard=btn)
    return markup

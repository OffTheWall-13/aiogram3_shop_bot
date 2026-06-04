from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from database.admin_base import *
main_btn = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Мои категории', callback_data='categories'),
     InlineKeyboardButton(text='Мои товары', callback_data='stuff')],
    [InlineKeyboardButton(text='Мои покупатели', callback_data='customers'),
     InlineKeyboardButton(text='Расслыка', callback_data='spam')],
    [InlineKeyboardButton(text='Администрация', callback_data='admin_info')]
])
def get_cat_btn():
    btn_cats = []
    cats = get_base_cat()
    if cats:
        for cat_id, cat_name in cats:
            btn_cats.append([InlineKeyboardButton(text=cat_name, callback_data=f'CatId_{cat_id}'),
                            InlineKeyboardButton(text='Удалить❌', callback_data=f'DelCat_{cat_id}')])

    btn_cats.append([InlineKeyboardButton(text='Добавить категорию', callback_data='AddNewCat')])
    btn_cats.append([InlineKeyboardButton(text='Вернуться на главную 🔙', callback_data='back_to_main')])

    mark_up = InlineKeyboardMarkup(inline_keyboard=btn_cats)
    return mark_up

def get_stuff_btn():
    btn_stuff = []
    stuff = get_all_stuff()

    if stuff:
        for prod_id, prod_name in stuff:
            btn_stuff.append([InlineKeyboardButton(text=prod_name, callback_data=f'ProductId_{prod_id}'),
                              InlineKeyboardButton(text='Удалить❌', callback_data=f'DelStuff_{prod_id}')])

    btn_stuff.append([InlineKeyboardButton(text='Добавить товар', callback_data='new')])
    btn_stuff.append([InlineKeyboardButton(text='Вернуться на главную 🔙', callback_data='back_to_main')])
    mark_up = InlineKeyboardMarkup(inline_keyboard=btn_stuff)

    return mark_up


def cats_btn():
    cat_list = []
    cats = get_base_cat()
    if cats:
        for cat_id, cat_name in cats:
            cat_list.append([InlineKeyboardButton(text=cat_name, callback_data=f'send_cat_id_{cat_id}')])

    markup = InlineKeyboardMarkup(inline_keyboard=cat_list)
    return markup


def change_info_product_btn(product_id):
    markup = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text='Изменить название', callback_data=f'chg_name_{product_id}')],
        [InlineKeyboardButton(text='Изменить цену', callback_data=f'chg_price_{product_id}')],
        [InlineKeyboardButton(text='Изменить категорию', callback_data=f'chg_cat_{product_id}')],
        [InlineKeyboardButton(text='Изменить характеристики', callback_data=f'chg_chars_{product_id}')],
        [InlineKeyboardButton(text='Изменить фото', callback_data=f'chg_img_{product_id}')]
    ])
    return markup


def cats_btn2():
    cat_list = []
    cats = get_base_cat()
    if cats:
        for cat_id, cat_name in cats:
            cat_list.append([InlineKeyboardButton(text=cat_name, callback_data=f'category_id_for_change_{cat_id}')])

    markup = InlineKeyboardMarkup(inline_keyboard=cat_list)
    return markup

send_msg_user = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='Отправить сообщение пользователю',
                                                                            callback_data='sendToUser')]])

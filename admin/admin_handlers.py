from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.filters import Command
from database.admin_base import *
from admin.admin_reply import main_btn, get_cat_btn, get_stuff_btn, cats_btn, change_info_product_btn, cats_btn2, \
    send_msg_user
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database.admin_base import save_cat_to_db
import os
from dotenv import load_dotenv

load_dotenv()


class Questions(StatesGroup):
    cat_name = State()
    product_name = State()
    product_price = State()
    product_desc = State()
    product_img = State()
    cat_id = State()

    chg_txt = State()  # стейт команды
    prod_id = State()  # стейт айди
    chg = State()  # стейт  стейт текст юзера
    prod_img = State()  # стейт для смены фоток

    user = State()
    user_text = State()

    spam_text = State()
    

token = os.getenv('TOKEN')
bot = Bot(token)

admin_route = Router()


@admin_route.message(Command('admin'))
async def command_admin(message: Message):
    chat_id = message.from_user.id
    role = get_role(chat_id)
    if role == 'admin':
        await message.answer(f'Здравствуйте, админ {message.from_user.first_name} !\nВыберите что хотите изменить',
                             reply_markup=main_btn)


@admin_route.callback_query(lambda call: 'categories' in call.data)
async def show_my_categories(call: CallbackQuery):
    await call.message.edit_text('Ваши категории\nЕсли удалите категорию, то все товары категории удалятся',
                                 reply_markup=get_cat_btn())


@admin_route.callback_query(lambda call: 'AddNewCat' in call.data)
async def add_new_cat(call: CallbackQuery, state: FSMContext):
    await state.set_state(Questions.cat_name)
    await call.message.edit_text('Введите название своей новой категории')


@admin_route.message(Questions.cat_name)
async def save_new_cat(message: Message, state: FSMContext):
    data = await state.update_data(cat_name=message.text)
    save_cat_to_db(data['cat_name'])
    await message.answer('Категории изменены: ', reply_markup=get_cat_btn())


@admin_route.callback_query(lambda call: 'DelCat' in call.data)
async def delete_cat(call: CallbackQuery):
    cat_id = int(call.data.split('_')[1])
    delete_cat_from_db(cat_id)
    delete_all_products(cat_id)
    await call.message.edit_text('Категории изменены: ', reply_markup=get_cat_btn())


@admin_route.callback_query(lambda call: 'back_to_main' in call.data)
async def back_to_main(call: CallbackQuery):
    await call.message.edit_text('Выберите что хотите изменить', reply_markup=main_btn)


# =============     Добавление товара       ==============================


@admin_route.callback_query(lambda call: 'stuff' in call.data)
async def show_my_products(call: CallbackQuery):
    await call.message.edit_text('Ваши товары: ',
                                 reply_markup=get_stuff_btn())


@admin_route.callback_query(F.data.startswith('new'))
async def add_new_prod(call: CallbackQuery, state: FSMContext):
    await state.set_state(Questions.product_name)
    await call.message.answer('Введите название товара: ')


@admin_route.message(Questions.product_name)
async def get_name_prod(message: Message, state: FSMContext):
    await state.update_data(product_name=message.text)
    await state.set_state(Questions.product_price)
    await message.answer('Введите цену товара: ')


@admin_route.message(Questions.product_price)
async def get_prod_price(message: Message, state: FSMContext):
    await state.update_data(product_price=message.text)
    await state.set_state(Questions.product_desc)
    await message.answer('Введите описание товара: ')


@admin_route.message(Questions.product_desc)
async def get_prod_price(message: Message, state: FSMContext):
    await state.update_data(product_desc=message.text)
    await state.set_state(Questions.product_img)
    await message.answer('Отправьте изображение товара: ')


@admin_route.message(Questions.product_img)
async def get_prod_photo(message: Message, state: FSMContext):
    photo = message.photo[0].file_id
    await state.update_data(product_img=photo)
    await state.set_state(Questions.cat_id)
    await message.answer('Выберите категорию для товара: ', reply_markup=cats_btn())


@admin_route.callback_query(F.data.startswith('send_cat_id_'))
async def get_cat_name(call: CallbackQuery, state: FSMContext):
    product_name = await state.get_value('product_name')
    cat_id = call.data.split('_')[-1]
    product_price = await state.get_value('product_price')
    product_desc = await state.get_value('product_desc')
    product_img = await state.get_value('product_img')

    image_name = '_'.join(product_name.split(' ')[0:7]).lower()
    url_image = f'media/phone/{image_name}.jpg'

    await call.message.bot.download(file=product_img, destination=url_image)
    save_new_product(cat_id, product_name, product_price, product_desc, url_image)
    await bot.answer_callback_query(call.id, 'Товар добавлен')
    await call.message.edit_text('Ваши товары', reply_markup=get_stuff_btn())


@admin_route.callback_query(F.data.startswith('DelStuff'))
async def delete_product(call: CallbackQuery):
    product_id = call.data.split('_')[1]
    delete_product_by_id(product_id)
    await bot.answer_callback_query(call.id, 'Товар успешно удален')
    await call.message.edit_text('Ваши товары', reply_markup=get_stuff_btn())


#       ================    Изменение данных товара     =============================


@admin_route.callback_query(lambda call: 'ProductId_' in call.data)
async def product_info(call: CallbackQuery, ):
    stuff_id = call.data.split('_')[-1]
    stuff_info = get_info_product_by_id(stuff_id)
    cat_name = get_cat_name_by_id(stuff_info[1])

    img = FSInputFile(stuff_info[-1])
    await bot.delete_message(call.message.chat.id, call.message.message_id)
    await call.message.answer_photo(photo=img, caption=f'''
Бренд: {cat_name}
Модель: {stuff_info[2]}
Цена: {stuff_info[3]}

Характеристики: 
{stuff_info[4]}''', reply_markup=change_info_product_btn(stuff_id))


@admin_route.callback_query(lambda call: 'chg' in call.data)
async def change_info_product(call: CallbackQuery, state: FSMContext):
    _, text, prod_id = call.data.split('_')
    await state.set_state(Questions.chg)
    await state.update_data(chg_txt=text)
    await state.update_data(prod_id=prod_id)
    await bot.delete_message(call.message.chat.id, call.message.message_id)
    if text == 'name':
        await call.message.answer('Введите новое название')

    elif text == 'price':
        await call.message.answer('Введите новую цену')


    elif text == 'cat':
        await call.message.answer('Выберите новую категорию:', reply_markup=cats_btn2())


    elif text == 'chars':
        await call.message.answer('Введите новые характеристики')


    elif text == 'img':
        await call.message.answer('Отправьте новую фотографию')
        await state.set_state(Questions.prod_img)


# ============================== Фукнция для смены категорий ===================================


@admin_route.callback_query(lambda call: 'category_id_for_change_' in call.data)
async def get_cat_changed(call: CallbackQuery, state: FSMContext):
    new_cat_id = call.data.split('_')[-1]
    prod_id = await state.get_value('prod_id')
    change_cat_product(prod_id, new_cat_id)

    stuff_info = get_info_product_by_id(prod_id)
    cat_name = get_cat_name_by_id(stuff_info[1])

    img = FSInputFile(stuff_info[-1])
    await bot.delete_message(call.message.chat.id, call.message.message_id)
    await call.message.answer_photo(photo=img, caption=f'''
Бренд: {cat_name}
Модель: {stuff_info[2]}
Цена: {stuff_info[3]}

Характеристики: 
{stuff_info[4]}''', reply_markup=change_info_product_btn(prod_id))


# ============================= функция смены фотографии товара ===============================


@admin_route.message(Questions.prod_img)
async def get_photo_changed(message: Message, state: FSMContext):
    photo = message.photo[-1].file_id
    await state.update_data(prod_img=photo)
    prod_id = await state.get_value('prod_id')
    prod_info = get_info_product_by_id(prod_id)
    image_name = '_'.join(prod_info[2].split(' ')[0:7]).lower()
    url_image = f'media/phone/{image_name}.jpg'
    await bot.download(file=photo, destination=url_image)
    change_img_product(prod_id, url_image)

    stuff_id = prod_id
    stuff_info = get_info_product_by_id(stuff_id)
    cat_name = get_cat_name_by_id(stuff_info[1])

    img = FSInputFile(stuff_info[-1])
    await bot.delete_message(message.chat.id, message.message_id)
    await message.answer_photo(photo=img, caption=f'''
    Бренд: {cat_name}
    Модель: {stuff_info[2]}
    Цена: {stuff_info[3]}

    Характеристики: 
    {stuff_info[4]}''', reply_markup=change_info_product_btn(prod_id))


# ============================== Функция для смены всего остального ============================

@admin_route.message(Questions.chg)
async def get_info_changed(message: Message, state: FSMContext):
    data = await state.update_data(chg=message.text)

    if data['chg_txt'] == 'name':
        change_name_product(data['prod_id'], data['chg'])

    elif data['chg_txt'] == 'price':
        change_price_product(data['prod_id'], data['chg'])

    elif data['chg_txt'] == 'chars':
        change_chars_product(data['prod_id'], data['chg'])

    elif data['chg_txt'] == 'img':
        await state.set_state(Questions.prod_img)

    stuff_id = data['prod_id']
    stuff_info = get_info_product_by_id(stuff_id)
    cat_name = get_cat_name_by_id(stuff_info[1])

    img = FSInputFile(stuff_info[-1])
    await bot.delete_message(message.chat.id, message.message_id)
    await message.answer_photo(photo=img, caption=f'''
Бренд: {cat_name}
Модель: {stuff_info[2]}
Цена: {stuff_info[3]}

Характеристики: 
{stuff_info[4]}''', reply_markup=change_info_product_btn(data['prod_id']))


# --------------------------------- получение данных и рассылка -------------------------------------


@admin_route.callback_query(lambda call: 'customers' in call.data)
async def get_info_users(call: CallbackQuery):
    list_users = get_users_from_db()
    text_users = ''
    i = 0
    for user in list_users:
        i += 1
        text_users += f'{i}. Имя: {user[1]}. Username: {user[-1]}. Номер телефона: {user[3]}\n'

    await call.message.answer(text_users, reply_markup=send_msg_user)


@admin_route.callback_query(lambda call: 'sendToUser' in call.data)
async def send_message_to_user(call: CallbackQuery, state: FSMContext):
    await state.set_state(Questions.user)
    await call.message.answer('Отправьте номер телефона пользователя')


@admin_route.message(Questions.user)
async def get_user_phone(message: Message, state: FSMContext):
    await state.update_data(user=message.text)
    await state.set_state(Questions.user_text)
    await message.answer('Введите текстовое сообщение пользователю')
    # user_tg_id = get_user_tg_id(data['user'])


@admin_route.message(Questions.user_text)
async def get_text_for_send(message: Message, state: FSMContext):
    data = await state.update_data(user_text=message.text)
    user_tg_id = get_user_tg_id(data['user'])
    await bot.send_message(user_tg_id, data['user_text'])
    await message.answer('Сообщение успешно отправлено')
    await message.answer('Выберите что хотите изменить', reply_markup=main_btn)


@admin_route.callback_query(lambda call: 'spam' in call.data)
async def make_mailing(call: CallbackQuery, state: FSMContext):
    await state.set_state(Questions.spam_text)
    await call.message.answer('Отправьте фото или текст для рассылки')


@admin_route.message(Questions.spam_text)
async def get_text_mailing(message: Message):
    list_users = get_users_from_db()
    if message.photo:
        photo = message.photo[-1].file_id
        caption = message.caption if message.caption else ''
        for user in list_users:
            await bot.send_photo(photo=photo, chat_id=user[2], caption=caption)
            await message.answer('Рассылка выполнена успешно')
    elif message.text:
        text = message.text
        for user in list_users:
            await bot.send_message(text=text, chat_id=user[2])

    await message.answer('Рассылка выполнена успешно')
    await message.answer('Выберите что хотите изменить', reply_markup=main_btn)


@admin_route.callback_query(lambda call: 'admin_info' in call.data)
async def get_other_admin(call: CallbackQuery):
    admins = get_admins_from_db(call.from_user.id)
    text_admins = 'Другие администраторы:\n'
    if admins:
        for admin in admins:
            text_admins += f'Имя: {admin[1]}. Username: {admin[-1]}. Номер телефона: {admin[3]}\n'
    else:
        text_admins = 'Других администраторов нет'

    await call.message.edit_text(text_admins, reply_markup=main_btn)
    
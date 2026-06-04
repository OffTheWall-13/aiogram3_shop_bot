import sqlite3


def get_role(chat_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select role from users where tg_id = ?
    ''', (chat_id,))
    role = cursor.fetchone()[0]
    return role


def get_base_cat():
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select * from categories
    ''')
    cats = cursor.fetchall()
    return cats


def save_cat_to_db(cat_name):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    insert into categories(cat_name) values (?)
    ''', (cat_name,))
    db.commit()
    db.close()


def delete_cat_from_db(cat_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    DELETE FROM categories WHERE cat_id = ?
    ''', (cat_id,))
    db.commit()
    db.close()


def delete_all_products(cat_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    DELETE FROM products WHERE cat_id = ?
    ''', (cat_id,))
    db.commit()
    db.close()


def get_all_stuff():
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select product_id, product_name from products
    ''')
    stuff = cursor.fetchall()
    return stuff


def save_new_product(*args):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    insert into products(cat_id, product_name, price, description, image)
    values(?, ?, ?, ?, ?)
    ''', args)
    db.commit()
    db.close()


def delete_product_by_id(product_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    DELETE FROM products WHERE product_id = ?
    ''', (product_id,))
    db.commit()
    db.close()


def get_info_product_by_id(stuff_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    SELECT * FROM products WHERE product_id = ?
    ''', (stuff_id,))
    prod_info = cursor.fetchone()
    db.commit()
    db.close()
    return prod_info


def get_cat_name_by_id(cat_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    SELECT cat_name FROM categories WHERE cat_id = ?
    ''', (cat_id,))
    cat_name = cursor.fetchone()[0]
    db.commit()
    db.close()
    return cat_name


def change_name_product(prod_id, prod_name):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    update products
    set product_name = ? where product_id = ?
    ''', (prod_name, prod_id))
    db.commit()
    db.close()


def change_price_product(prod_id, prod_price):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    update products
    set price = ? where product_id = ?
    ''', (prod_price, prod_id))
    db.commit()
    db.close()


def change_cat_product(prod_id, cat_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    update products
    set cat_id = ? where product_id = ?
    ''', (cat_id, prod_id))
    db.commit()
    db.close()


def change_chars_product(prod_id, chars):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    update products
    set description = ? where product_id = ?
    ''', (chars, prod_id))
    db.commit()
    db.close()


def change_img_product(prod_id, img_url):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    update products
    set image = ? where product_id = ?
    ''', (img_url, prod_id))
    db.commit()
    db.close()


def get_users_from_db():
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select * from users where role = 'user'
    ''')
    customers = cursor.fetchall()
    db.commit()
    db.close()
    return customers


def get_user_tg_id(phone):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select tg_id from users where phone = ?
    ''', (phone,))
    tg_id = cursor.fetchone()[0]
    db.commit()
    db.close()
    return tg_id


def get_admins_from_db(tg_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select * from users where role = 'admin' and tg_id != ?
    ''', (tg_id,))
    other_admins = cursor.fetchall()
    db.commit()
    db.close()
    return other_admins
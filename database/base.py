import sqlite3


def create_user_table():
    db = sqlite3.connect('shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users(
        id integer primary key autoincrement,
        full_name TEXT,
        tg_id BIGINT NOT NULL unique,
        phone TEXT,
        role VARCHAR(30) default 'user',
        username VARCHAR(50)
    );
    ''')
    db.commit()
    db.close()


# create_user_table()

def create_card_table():
    db = sqlite3.connect('shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS cards(
        id integer primary key autoincrement,
        user_id references users(user_id),
        total_price decimal(12, 2) default 0,
        total_products integer default 0
    )
    ''')
    db.commit()
    db.close()


# create_card_table()

def create_card_products_table():
    db = sqlite3.connect('shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS card_products(
        card_product_id INTEGER primary key autoincrement,
        card_id integer references cards(id) unique,
        product_name VARCHAR(100) not null unique,
        quantity integer not null,
        final price decimal(12, 2) not null
        
    );
    ''')
    db.commit()
    db.close()


# create_card_products_table()

def create_cats_table():
    db = sqlite3.connect('shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS categories(
        cat_id INTEGER primary key autoincrement,
        cat_name VARCHAR(50) not null unique
    )
    ''')
    db.commit()
    db.close()


# create_cats_table()

def create_table_products():
    db = sqlite3.connect('shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS products(
        product_id INTEGER primary key autoincrement,
        cat_id INTEGER not null,
        product_name VARCHAR(100) unique,
        price decimal(12,2) not null,
        description TEXT,
        image TEXT,
        
        foreign key(cat_id) references categories(cat_id)
    )
    ''')
    db.commit()
    db.close()


# create_table_products()
9


def select_by_id(chat_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select * from users where tg_id = ?
    ''', (chat_id,))
    user = cursor.fetchone()
    return user


def register_user(full_name, chat_id, phone, username):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    insert into users(full_name, tg_id, phone, username)
    values(?, ?, ?, ?)
    ''', (full_name, chat_id, phone, username))
    db.commit()
    db.close()


def insert_into_card(chat_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    insert into cards(user_id) 
    values((select id from users where tg_id = ?))
    ''', (chat_id,))
    db.commit()
    db.close()


def get_all_categories():
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select * from categories
    ''')
    cats = cursor.fetchall()
    db.commit()
    db.close()
    return cats


def get_products_by_cat_id(cat_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select * from products where cat_id = ?
    ''', (cat_id,))
    products = cursor.fetchall()
    db.commit()
    db.close()
    return products


def get_products_id_name_by_category(cat_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select product_id, product_name from products
    where cat_id = ?
    ''', (cat_id,))
    products = cursor.fetchall()
    db.commit()
    db.close()
    return products


def get_detail_product_by_id(product_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select * from products
    where product_id = ?
    ''', (product_id,))
    products = cursor.fetchone()
    db.commit()
    db.close()
    return products


def get_user_card_id(chat_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select id from cards where user_id = (select id from users where tg_id = ?)
    ''', (chat_id,))
    card_id = cursor.fetchone()[-1]
    db.commit()
    db.close()
    return card_id


def get_quantity(card_id, product_name):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select quantity from card_products
    where card_id = ? and product_name = ?
    ''', (card_id, product_name))
    quantity = cursor.fetchone()[0]
    db.commit()
    db.close()
    return quantity


def insert_or_upgrade_card_products(card_id, product_name, quantity, final_price):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    try:
        cursor.execute('''
        insert into card_products(card_id, product_name, quantity, final)
        values (?, ?, ?, ?)
        ''', (card_id, product_name, quantity, final_price))
        db.commit()
        return True
    except:
        cursor.execute('''
        update card_products
        set quantity = ?, final = ? 
        where product_name = ? and card_id = ?
        ''', (quantity, final_price, product_name, card_id))
        db.commit()
        return False
    finally:
        db.close()


def get_users_products(card_id):
    db = sqlite3.connect('database/shop_bot_base.db')
    cursor = db.cursor()
    cursor.execute('''
    select product_name, quantity, final from card_products
    where card_id = ?
    ''', (card_id,))
    users_products = cursor.fetchall()
    db.commit()
    db.close()
    return users_products


# def get_total_data(card_id):
#     db = sqlite3.connect('database/swag_base.db')
#     cursor = db.cursor()
#     cursor.execute('''
#     select
#     ''')

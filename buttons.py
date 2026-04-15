from itertools import product

from aiogram.types import Message, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from sqlalchemy import select
from db import sessions, Product, Seller


def role_button():
    rkb = ReplyKeyboardBuilder()
    rkb.add(*[
        KeyboardButton(text='Sotuvchi 🧑‍💻'),
        KeyboardButton(text='Mijoz 🧑🏼‍💼')
    ])
    rkb.adjust(2 , repeat=True)
    markub = rkb.as_markup(resize_keyboard=True)
    return markub

def phone_number_button():
    rkb = ReplyKeyboardBuilder()
    rkb.add(*[KeyboardButton(text='📞 Telefon raqamni yuborish', request_contact=True)])
    return rkb.as_markup(resize_keyboard=True,one_time_keyboard=True)


def seller_button():
    rkb = ReplyKeyboardBuilder()
    rkb.add(*[
        KeyboardButton(text='➕ Mahsulot qo‘shish'),
        KeyboardButton(text='✏️ Mahsulot edit qilish'),
        KeyboardButton(text="❌ Mahsulot o'shirish") ,
        KeyboardButton(text="📋 Mening mahsulotlarim")
    ])
    rkb.adjust(2, repeat=True)
    markub = rkb.as_markup(resize_keyboard=True)
    return markub

def customer_button():
    query = select(Product)
    results = sessions.execute(query)
    products = results.scalars().all()

    ikb = InlineKeyboardBuilder()

    ikb.add(*[
        InlineKeyboardButton(text='🛍 Mahsulotlarni korish', callback_data='showproducts'),
        InlineKeyboardButton(text='📦 Buyurtmalar',callback_data='orders'),
        InlineKeyboardButton(text='🛒 Sotib olish',callback_data="buy")
    ])
    ikb.adjust(2, repeat=True)
    markub = ikb.as_markup()
    return markub

def confirm_button(product_id: int):
    ikb = InlineKeyboardBuilder()

    ikb.button(
        text="✅ Tasdiqlash",
        callback_data=f"confirm_{product_id}"
    )

    ikb.button(
        text="❌ Bekor qilish",
        callback_data="cancel"
    )

    ikb.adjust(2)
    return ikb.as_markup()

    ikb.adjust(1)
    return ikb.as_markup()

def buy_products_list_button():
    query = select(Product)
    result = sessions.execute(query)
    products = result.scalars().all()

    ikb = InlineKeyboardBuilder()

    for product in products:
        ikb.add(InlineKeyboardButton(text=product.product_name, callback_data=f"show_products_{product.id}")
        )

    ikb.adjust(2 , repeat=True)
    return ikb.as_markup()

def products_list_button(seller_id):
    query = select(Product).where(Product.seller_id == seller_id)
    result = sessions.execute(query)
    products = result.scalars().all()

    ikb = InlineKeyboardBuilder()

    for product in products:
        ikb.add(InlineKeyboardButton(text=product.product_name,callback_data='products1')
        )

    ikb.adjust(2 , repeat=True)
    return ikb.as_markup()

def show_pdoructs_button():
    products = sessions.execute(select(Product)).scalars().all()

    ikb = InlineKeyboardBuilder()

    for product in products:
        ikb.button(
            text=product.product_name,
            callback_data=f"show_products_{product.id}"
        )

    ikb.button(
        text="Search 🔍",
        switch_inline_query_current_chat=""
    )

    ikb.adjust(2)
    return ikb.as_markup()

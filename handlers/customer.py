from aiogram.types import CallbackQuery

from db import Customer, sessions, Seller, Product, Order
from aiogram import Bot, Dispatcher, F
from aiogram.fsm.context import FSMContext
from buttons import *
from db import Customer, sessions, Seller, Product, Order
from states import *
from sqlalchemy import insert, update, delete, select
from loader import dp

@dp.message(F.text == 'Mijoz 🧑🏼‍💼')
async def mijoz(message: Message, state: FSMContext):
    await state.set_state(CustomerRegisterState.username)
    await message.answer("✍️ Registratsiya boshlandi Mahsus USERNAME kiriting")


@dp.message(CustomerRegisterState.username)
async def mijoz_name(message: Message, state: FSMContext):
    await state.update_data(username=message.text)
    await state.set_state(CustomerRegisterState.phone)
    await message.answer(
        '📞 Endi telefor raqamingizni kiritnig',
        reply_markup=phone_number_button()
    )


@dp.message(CustomerRegisterState.phone)
async def mijoz_phone(message: Message, state: FSMContext):
    await state.update_data(phone=message.contact.phone_number)
    await state.set_state(CustomerRegisterState.password)
    await message.answer('🔐 Endi yangi parolni kiriting')


@dp.message(CustomerRegisterState.password)
async def mijoz_password(message: Message, state: FSMContext):
    await state.update_data(password=message.text)

    data = await state.get_data()
    telegram_id = message.from_user.id

    query = insert(Customer).values(
        telegram_id=telegram_id,
        username=data["username"],
        phone=data["phone"],
        password=data["password"]
    )

    sessions.execute(query)
    sessions.commit()

    await state.clear()
    await message.answer(
        'Siz mijoz roliga muvofaqiyatli registratsiyadan otingiz ✅',
        reply_markup=customer_button()
    )


@dp.callback_query(F.data == "showproducts")
async def show_products(callback_query: CallbackQuery):
    await callback_query.message.answer("🛍 Mahsulotlar ro'yhati :\n",reply_markup=show_pdoructs_button())

@dp.callback_query(F.data == "buy")
async def buy(callback_query: CallbackQuery):
    await callback_query.message.answer("🛍 Sotipolsa boladigan mahsulotlar ro'yhati :\n",reply_markup=buy_products_list_button())

@dp.callback_query(F.data.startswith("show_products_"))
async def buy_products(callback_query: CallbackQuery):
    product_id = int(callback_query.data.split("_")[-1])

    await callback_query.message.answer("Ushbu mahsulotni harid qilasizmi ❓",reply_markup=confirm_button(product_id))

@dp.callback_query(F.data.startswith("confirm_"))
async def confirm_sbutton(callback_query: CallbackQuery):
    product_id = int(callback_query.data.split("_")[-1])
    query = select(Customer).where(Customer.telegram_id == callback_query.from_user.id)
    result = sessions.execute(query)
    customer = result.scalar_one_or_none()

    query = insert(Order).values(product_id=product_id,customer_id=customer.id)
    sessions.execute(query)
    sessions.commit()

    await callback_query.message.answer("✅ Buyurtma qabul qilindi!")

@dp.callback_query(F.data == "cancel")
async def cancel(callback_query: CallbackQuery):
    await callback_query.message.answer("❌ Bekor qilindi")

@dp.callback_query(F.data == "orders")
async def orders(callback_query: CallbackQuery):
    telegram_id = callback_query.from_user.id
    query1 = select(Order, Product, Customer).join(Order.product).join(Order.customer).where(Customer.telegram_id == telegram_id)
    result1 = sessions.execute(query1)

    for order, product, customer in result1:
        if telegram_id == customer.telegram_id:
            await callback_query.message.answer(f"📦 {product.id})"
                f"{product.product_name}\n"
                f"{product.price}\n"
                f"{product.description}\n")

    await callback_query.message.answer("Sizning barcha buyurtmalaringiz ")


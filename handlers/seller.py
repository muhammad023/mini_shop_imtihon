from db import Customer, sessions, Seller, Product, Order
from aiogram import Bot, Dispatcher, F
from aiogram.fsm.context import FSMContext
from buttons import *
from db import Customer, sessions, Seller, Product, Order
from states import *
from sqlalchemy import insert, update, delete, select
from loader import dp

@dp.message(F.text == 'Sotuvchi 🧑‍💻')
async def sotuvchi(message: Message, state: FSMContext):
    await state.set_state(SellerRegisterState.username)
    await message.answer("✍️ Registratsiya boshlandi Mahsus USERNAME kiriting")


@dp.message(SellerRegisterState.username)
async def sotuvchi_name(message: Message, state: FSMContext):
    await state.update_data(username=message.text)
    await state.set_state(SellerRegisterState.phone)
    await message.answer(
        '📞 Endi telefor raqamingizni kiritnig',
        reply_markup=phone_number_button()
    )


@dp.message(SellerRegisterState.phone)
async def sotuvchi_phone(message: Message, state: FSMContext):
    await state.update_data(phone=message.contact.phone_number)
    await state.set_state(SellerRegisterState.password)
    await message.answer('🔐 Endi yangi parolni kiriting')


@dp.message(SellerRegisterState.password)
async def sotuvchi_password(message: Message, state: FSMContext):
    await state.update_data(password=message.text)

    data = await state.get_data()

    query = insert(Seller).values(
        telegram_id=message.from_user.id,
        username=data["username"],
        phone=data["phone"],
        password=data["password"]
    )

    sessions.execute(query)
    sessions.commit()

    await state.clear()
    await message.answer(
        'Siz sotuvchi roliga muvofaqiyatli registratsiyadan otingiz ✅',
        reply_markup=seller_button()
    )


# ---------------- PRODUCT ADD ----------------
@dp.message(F.text == '➕ Mahsulot qo‘shish')
async def mahsulot(message: Message, state: FSMContext):
    await state.set_state(SellerState.product_name)
    await message.answer('📦 Mahsulot nomini kiriting')


@dp.message(SellerState.product_name)
async def mahsulot_name(message: Message, state: FSMContext):
    await state.update_data(product_name=message.text)
    await state.set_state(SellerState.price)
    await message.answer('📦 Mahsulot narxini kiriting')


@dp.message(SellerState.price)
async def mahsulot_price(message: Message, state: FSMContext):
    await state.update_data(price=message.text)
    await state.set_state(SellerState.description)
    await message.answer('📦 Mahsulot tafsisini kiriting')


@dp.message(SellerState.description)
async def mahsulot_description(message: Message, state: FSMContext):
    await state.update_data(description=message.text)

    stmt = select(Seller).where(Seller.telegram_id == message.from_user.id)
    result = sessions.execute(stmt)
    seller = result.scalar_one_or_none()

    if not seller:
        await message.answer("Siz sotuvchi sifatida ro'yxatdan o'tmagansiz!")
        return

    data = await state.get_data()

    new_product = Product(
        product_name=data["product_name"],
        price=data["price"],
        description=data["description"],
        seller_id=seller.id
    )

    sessions.add(new_product)
    sessions.commit()

    await state.clear()
    await message.answer("Mahsulotingiz muvofaqiyatli qo'shildi ✅")


@dp.message(F.text == "❌ Mahsulot o'shirish")
async def delete_product(message: Message, state : FSMContext):
    await state.set_state(SellerState.delete_product_id)
    await message.answer("🗑 O'chirmoqchi b'olgan mahsulotingizni ID sini kiriting ")


@dp.message(SellerState.delete_product_id)
async def delete_product_state(message: Message, state: FSMContext):
    delete_product_id = message.text
    await state.update_data(delete_product_id=delete_product_id)
    data = await state.get_data()
    product_id = int(data.get("delete_product_id"))
    query = delete(Product).where(Product.id == product_id)
    sessions.execute(query)
    sessions.commit()
    await state.clear()
    await message.answer("Mahsulot muvofaqiyatli o'chirildi ✅")


@dp.message(F.text == "✏️ Mahsulot edit qilish")
async def edit_product(message: Message, state: FSMContext):
    await state.set_state(EditProductState.product_id)
    await message.answer("O'zgartirish kiritmoqchi bo'lgan productingizni ID sini kiriting")

@dp.message(EditProductState.product_id)
async def edit_product_state(message: Message, state: FSMContext):
    edit_product_id = message.text
    await state.update_data(product_id=edit_product_id)
    await state.set_state(EditProductState.new_name)
    await message.answer("📦 Mahsulotga yangi nomni kiriting ")

@dp.message(EditProductState.new_name)
async def edit_productname_state(message: Message, state: FSMContext):
    product_name = message.text
    await  state.update_data(new_name=product_name)
    await state.set_state(EditProductState.new_price)
    await message.answer("📦 Mahsulotga yangi narx kiriting ")

@dp.message(EditProductState.new_price)
async def edit_price(message: Message, state: FSMContext):
    price = message.text
    await state.update_data(new_price=price)
    await state.set_state(EditProductState.new_description)
    await message.answer("📦 Mahsulotga yangi tafsi kiriting ")

@dp.message(EditProductState.new_description)
async def edit_description(message: Message, state: FSMContext):
    description = message.text
    await state.update_data(new_description=description)
    data = await state.get_data()
    product_id = int(data.get("product_id"))
    print(data)
    print(product_id)
    product_name = data.get("new_name")
    new_price = data.get("new_price")
    new_decription = data.get("new_description")
    query = update(Product).where(Product.id == product_id).values(product_name=product_name,price=new_price,description=new_decription)
    sessions.execute(query)
    sessions.commit()
    await state.clear()
    await message.answer("📦 Mahsulot muvofaqiyatli o'zgartirildi ✅")





@dp.message(F.text == "📋 Mening mahsulotlarim")
async def my_products(message: Message):
    user_id = message.from_user.id
    query = select(Seller.id).where(Seller.telegram_id == user_id)
    result = sessions.execute(query)
    seller_id = result.scalar()
    await message.answer("📦 Sizning mahsulotlaringiz\n\n", reply_markup=products_list_button(seller_id=seller_id))

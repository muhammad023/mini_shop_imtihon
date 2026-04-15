from aiogram.fsm.state import StatesGroup, State



class SellerState(StatesGroup):
    product_name = State()
    price = State()
    description = State()
    product_id = State()
    delete_product_id = State()
    new_name = State()
    new_price = State()


class SellerRegisterState(StatesGroup):
    username = State()
    phone = State()
    password = State()

class CustomerState(StatesGroup):
    search = State()
    order = State()

class CustomerRegisterState(StatesGroup):
    username = State()
    phone = State()
    password = State()

class EditProductState(StatesGroup):
    product_id = State()
    new_name = State()
    new_price = State()
    new_description = State()
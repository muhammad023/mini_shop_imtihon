from sqlalchemy import Column, Integer, String, ForeignKey, create_engine
from sqlalchemy.dialects.mysql import VARCHAR, DECIMAL, BIGINT
from sqlalchemy.orm import relationship, DeclarativeBase, Mapped, Session, mapped_column
from typing import List


engine = create_engine(
    "postgresql://postgres:11@minimarket_db:5432/postgres"
)
sessions = Session(engine)


class Base(DeclarativeBase):
    pass


class Seller(Base):
    __tablename__ = 'sellers'

    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id: Mapped[int] = mapped_column(BIGINT, unique=True)
    username: Mapped[str] = mapped_column(VARCHAR(50), unique=True, nullable=False)
    phone: Mapped[str] = mapped_column(VARCHAR(20), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(VARCHAR(20), nullable=False)

    products: Mapped[List["Product"]] = relationship("Product", back_populates="seller")


class Customer(Base):
    __tablename__ = 'customers'
    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id: Mapped[int] = mapped_column(BIGINT, unique=True)
    username: Mapped[str] = mapped_column(VARCHAR(50), unique=True, nullable=False)
    phone: Mapped[str] = mapped_column(VARCHAR(20), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(VARCHAR(20), nullable=False)

    orders: Mapped[List["Order"]] = relationship("Order", back_populates="customer")


class Product(Base):
    __tablename__ = 'products'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    product_name: Mapped[str] = mapped_column(VARCHAR(255), nullable=False)
    price: Mapped[float] = mapped_column(DECIMAL(10, 2), nullable=False)
    description: Mapped[str] = mapped_column(VARCHAR(255), nullable=False)

    seller_id: Mapped[int] = mapped_column(BIGINT, ForeignKey('sellers.id'))

    seller: Mapped["Seller"] = relationship("Seller", back_populates="products")
    orders: Mapped[List["Order"]] = relationship("Order", back_populates="product")


class Order(Base):
    __tablename__ = 'orders'
    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(BIGINT, ForeignKey('products.id'))
    customer_id: Mapped[int] = mapped_column(BIGINT, ForeignKey('customers.id'))

    customer: Mapped["Customer"] = relationship("Customer", back_populates="orders")
    product: Mapped["Product"] = relationship("Product", back_populates="orders")


Base.metadata.create_all(engine)
from sqlalchemy import create_engine, String, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session, relationship


# Создаём базовый класс
class Base(DeclarativeBase):
    pass


# Описываем таблицу
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    age: Mapped[int] = mapped_column(nullable=True)

# Родительская таблица (Пользователь)
class User1(Base):
    __tablename__ = "users1"  # Было "users" — из-за этого был конфликт

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))

    orders: Mapped[list["Order"]] = relationship(back_populates="user1")


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    product: Mapped[str] = mapped_column(String(100))

    # Теперь это имя точно совпадает с __tablename__ у User1
    user_id: Mapped[int] = mapped_column(ForeignKey("users1.id"))

    user1: Mapped["User1"] = relationship(back_populates="orders")
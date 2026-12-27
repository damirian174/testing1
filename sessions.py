from sqlalchemy import create_engine, String, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from models import User, Order, User1
from sqlalchemy import select, desc
engine = create_engine("sqlite:///my_database.db", echo=False)

def Create():
    with Session(engine) as session:
        users = [
            User(name="Иван", age=25),
            User(name="Мария", age=30),
            User(name="Пётр", age=None)
        ]
        session.add_all(users)
        session.commit()
        print("✅ Данные добавлены!")

def Read():
    # === ЧИТАЕМ ДАННЫЕ ===
    with Session(engine) as session:
        all_users = session.query(User).all()
        print("\n📋 Все пользователи:")
        for user in all_users:
            print(f"ID: {user.id}, Имя: {user.name}, Возраст: {user.age}")

def Read_order():
    # === ЧИТАЕМ ДАННЫЕ ===
    with Session(engine) as session:
        orders = session.query(Order).all()
        print("\n📋 Все пользователи:")
        for order in orders:
            print(f"ID: {order.id}, название {order.product}")

def create_twotables():
    with Session(engine) as session:
        ivan = User1(
            name="Иван",
            orders=[
                Order(product="Ноутбук"),
                Order(product="Мышка")
            ]
        )
        maria = User1(
            name="Мария",
            orders=[
                Order(product="Телефон")
            ]
        )
        petr = User1(name="Пётр")  # Без заказов

        session.add_all([ivan, maria, petr])
        session.commit()
        print("✅ Данные с внешними ключами добавлены!")


def Read_twotable():
    with Session(engine) as session:
        # INNER JOIN (Пётр без заказов сюда не попадёт)
        stmt = select(User.name, Order.product).join(Order, User.id == Order.user_id)

        # Для LEFT OUTER JOIN (чтобы увидеть и Петра с None вместо товара):
        # stmt = select(User.name, Order.product).outerjoin(Order, User.id == Order.user_id)

        rows = session.execute(stmt).all()
        for name, product in rows:
            print(f"Покупатель: {name} — Товар: {product}")

def Read_filter():
    with Session(engine) as session:
        user_filter = session.scalars(select(User).where(User.name == "Иван"))
        for user in user_filter:
            print(f"ID: {user.id}, Имя: {user.name}, Возраст: {user.age}")


def Read_first():
    with Session(engine) as session:
        # 1. Добавляем 's' -> scalars()
        user_first = session.scalars(select(User).where(User.age > 20)).first()

        # 2. Вместо цикла for просто проверяем, нашёлся ли пользователь
        if user_first:
            print(f"ID: {user_first.id}, Имя: {user_first.name}, Возраст: {user_first.age}")
        else:
            print("Пользователь не найден")

def Read_execute():
    with Session(engine) as session:
        stmt = select(User.name, User.age)
        rows = session.execute(stmt).all()

        for name, age in rows:
            print(f"{name}: {age}")
def Read_orderby():
    with Session(engine) as session:


        # Фильтр + сортировка по убыванию + лимит и отступ
        stmt = (
            select(User)
            .where(User.age >= 20, User.name != "Пётр")  # условия через запятую = AND
            .order_by(desc(User.age))  # от старших к младшим
            .limit(5)  # взять максимум 5 записей
            .offset(0)  # пропустить первые N (для страниц)
        )
        users = session.scalars(stmt).all()
        for user in users:
            print(f"ID: {user.id}, Имя: {user.name}, Возраст: {user.age}")

def Update(name, age):
    with Session(engine) as session:
        user = session.scalar(select(User).where(User.name == name))
        if user:
            user.age = age  # Просто меняем значение атрибута
            session.commit()  # Сохраняем изменения
            print(f"✏️ Возраст пользователя {user.name} обновлён на {user.age}")

def Delete(id):
    with Session(engine) as session:
        user = session.scalar(select(User).where(User.id == id))

        if user:
            session.delete(user)  # Помечаем объект на удаление
            session.commit()  # Подтверждаем
            print(f"🗑️ Пользователь {user.name} удалён")


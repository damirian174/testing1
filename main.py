import sqlalchemy


from sqlalchemy import create_engine, String
from sqlalchemy.orm import  Session
from models import Base
from sessions import engine, Read_filter, Read_first, Read_execute, Read_orderby, create_twotables, Read_twotable, \
    Read_order
from sessions import Create, Read, Update, Delete
# Подключаемся к БД

# Создаём таблицу (если её ещё нет)
Base.metadata.create_all(engine)


# create_twotables()

Read_twotable()
Read_order()

# # Create()
# print('выберите операции ниже')
# g = int(input('выберите действия 1- прочитать данные пользователей 2- другое: '))
# if g==1:
#     Read_orderby()
# elif g==2:
#     print('вы выбрали команду обновление')
#     name = input('Введите имя: ')
#     age = int(input('Введите возраст'))
#     Update(name,age)
# elif g==3:
#     print('вы выбрали команду удаление')
#     id = int(input('Введите id для удаления '))
#     Delete(id)
# else:
#     print('нет такого  действия')





























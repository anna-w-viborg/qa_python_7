from generator import Generator
from conftest import *

class Responses:
    COURIER_CREATION_SUCCESS = {'ok': True}
    COURIER_EXIST = {"message": "Этот логин уже используется"}
    COURIER_EMPTY_FIELD = {'code': 400, "message": "Недостаточно данных для создания учетной записи"}
    COURIER_UNEXIST = {'code': 404, "message": "Учетная запись не найдена"}

class EmptyField:
    empty_field = [
        {'login': Generator.login_generate(10),'password': Generator.password_generate(10)},
        {'login': Generator.login_generate(10),'firstName': Generator.name_generate(10)},
        {'password': Generator.password_generate(10),'firstName': Generator.name_generate(10)}
    ]


class DataForOrder:
    data_for_order = {
        "firstName": "Шрек",
        "lastName": "Грязевич",
        "address": "Болото, 1",
        "metroStation": "Домодедовская",
        "phone": "+7 800 200 20 20",
        "rentTime": 2,
        "deliveryDate": "2025-09-03",
        "comment": "Оставить у двери и убираться к черту",
        "color": ["BLACK"]
    }

    scooter_color = [['BLACK'], ['GRAY'], (['BLACK'], ['GRAY']), ['']]




#class WrongField:
    #e_field = [
     #   {'login' : courier_creation["login"], 'password': ""},
      #  {'login' : "", 'password': courier_creation["password"]}
    #]
    #w_field = [
    #{'login': Generator.login_generate(9), 'password': courier_creation["password"]},
    #{'login': courier_creation["login"], 'password': Generator.password_generate(9)}
    #]
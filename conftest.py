import pytest
from generator import Generator
import requests
from urls import Urls
import allure
from data_for_registration import DataForOrder

@allure.title('Авторизация курьера')
@pytest.fixture
def courier_authorization():
    with allure.step('Генерация данных для создания курьера'):
        login = Generator.login_generate(10)
        password = Generator.password_generate(10)
        name = Generator.password_generate(10)
    with allure.step('Создание словаря для подставления в тело запроса создания курьера'):
        creation_body = {"login":login, "password":password, "firstName":name}
    with allure.step('Создание словаря для подставления в тело запроса авторизации курьера'):
        login_body = {"login":login, "password":password}
    with allure.step('Отправка запроса на создание курьера'):
        creation = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", json=creation_body)
    with allure.step('Отправка запроса на авторизацию созданного курьера'):
        login_in = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", json=login_body)
    yield creation_body
    with allure.step('Удаление созданного курьера после завершения теста'):
        requests.delete(f"{Urls.MAIN_URL}{Urls.COURIER_DELETE_HANDLE}{login_in.json()['id']}")

@pytest.fixture
def courier_creation():
    with allure.step('Генерация данных для создания курьера'):
        login = Generator.login_generate(10)
        password = Generator.password_generate(10)
        name = Generator.password_generate(10)
    with allure.step('Создание словаря для подставления в тело запроса создания курьера'):
        creation_body = {"login":login, "password":password, "firstName":name}
    with allure.step('Создание словаря для подставления в тело запроса авторизации курьера'):
        login_body = {"login":login, "password":password}
    yield creation_body
    with allure.step('Авторизация созданного курьера для удаления после завершения теста'):
        login_in = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", json=login_body)
    with allure.step('Игнорирование удаления курьера в случае ошибки и невозможности удалить'):
        if login_in.status_code == 200:
            try:
                response_data = login_in.json()
                if "id" in response_data:
                    courier_id = response_data["id"]
                    requests.delete(f'{Urls.MAIN_URL}{Urls.COURIER_DELETE_HANDLE}{courier_id}')
            except KeyError:
                pass


@pytest.fixture
def order_creation():
    order_data = DataForOrder.data_for_order
    with allure.step("Создание заказа"):
        response = requests.post(f"{Urls.MAIN_URL}{Urls.ORDER_CREATION}", json=order_data)
        track_number = response.json().get('track')
        yield track_number
        if track_number:
            with allure.step("Отмена заказа после теста"):
                cancel_response = requests.put(f"{Urls.MAIN_URL}{Urls.ORDER_CANCEL}{track_number}")



import pytest
from generator import Generator
import requests
from urls import Urls

#@pytest.fixture
#def courier_creation():
#    login = Generator.login_generate(10)
#    password = Generator.password_generate(10)
#    name = Generator.password_generate(10)
#    creation_body = {"login":login, "password":password, "firstName":name}
#    login_body = {"login":login, "password":password}
#    yield creation_body
#    login_in = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", json=login_body)
#    requests.delete(f'{Urls.MAIN_URL}{Urls.COURIER_DELETE_HANDLE}{login_in.json()["id"]}')

@pytest.fixture
def courier_authorization():
    login = Generator.login_generate(10)
    password = Generator.password_generate(10)
    name = Generator.password_generate(10)
    creation_body = {"login":login, "password":password, "firstName":name}
    login_body = {"login":login, "password":password}
    creation = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", json=creation_body)
    login_in = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", json=login_body)
    yield creation_body
    requests.delete(f"{Urls.MAIN_URL}{Urls.COURIER_DELETE_HANDLE}{login_in.json()['id']}")

@pytest.fixture
def courier_creation():
    login = Generator.login_generate(10)
    password = Generator.password_generate(10)
    name = Generator.password_generate(10)
    creation_body = {"login":login, "password":password, "firstName":name}
    login_body = {"login":login, "password":password}
    yield creation_body
    login_in = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", json=login_body)
    if login_in.status_code == 200:
        try:
            response_data = login_in.json()
            if "id" in response_data:
                courier_id = response_data["id"]
                requests.delete(f'{Urls.MAIN_URL}{Urls.COURIER_DELETE_HANDLE}{courier_id}')
            else:
                print("ID курьера не найден, удаление не требуется")
        except KeyError:
            print("Ошибка при получении ID курьера, пропускаем удаление")



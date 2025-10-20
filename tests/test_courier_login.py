import pytest
import allure
import requests
from urls import Urls
from generator import Generator
from conftest import *
from data_for_registration import *

class TestCourierLogin:

    #курьер может авторизоваться;
    #для авторизации нужно передать все обязательные поля;
    #успешный запрос возвращает id.
    @allure.title('Тест авторизации курьера')
    @allure.description('При заполнении всех обязательных полей валидными данными происходит авторизация курьера')
    def test_courier_login_positive_flow(self, courier_authorization):
        with allure.step('Отправка данных для авторизации курьера'):
            response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", json=courier_authorization)
        with allure.step('Получаем id авторизованного курьера'):
            courier_id = response.json()["id"]
        with allure.step('Проверяем статус ответа и что id авторизованного курьера отображается (не пустой)'):
            assert response.status_code == 200 and courier_id != ""

    # если авторизоваться под несуществующим пользователем, запрос возвращает ошибку;
    @allure.title('Авторизация несуществующего пользователя')
    @allure.description('При попытке авторизации несуществующего пользователя выходит ошибка')
    def test_courier_login_authorization_unexist_error(self):
        with allure.step('Создание данных несуществующего пользователя для авторизации'):
            login_data = {"login": Generator.login_generate(10), "password": Generator.password_generate(10)}#        # response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", json=login_data)
        with allure.step('Отправление данных несуществующего пользователя'):
            response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", json=login_data)
        with allure.step('Проверка статуса и текста ответа'):
            assert response.status_code == 404 and response.json() == Responses.COURIER_UNEXIST

    @allure.title('Авторизация с пустым паролем')
    @allure.description('При попытке авторизации с пустым паролем выходит ошибка')
    #пустой пароль
    def test_courier_login_empty_password(self, courier_creation):
        with allure.step('Создание данных для авторизации с пустым паролем'):
            ddd = {'login' : courier_creation["login"], 'password': ""}
        with allure.step('Отправка запроса на авторизацию с пустым паролем'):
            response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", json=ddd)
        with allure.step('Проверка статуса и текста ответа'):
            assert response.status_code == 400 and response.json()==Responses.COURIER_EMPTY_FIELD

    @allure.title('Авторизация с пустым логином')
    @allure.description('При попытке авторизации с пустым логином выходит ошибка')
    #пустой логин
    def test_courier_login_empty_login(self, courier_creation):
        with allure.step('Создание данных для авторизации с пустым логином'):
            ddd = {'login': "", 'password': courier_creation["password"]}
        with allure.step('Отправка данных для авторизации с пустым логином'):
            response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", json=ddd)
        with allure.step('Проверка статуса и текста ответа'):
            assert response.status_code == 400 and response.json()==Responses.COURIER_EMPTY_FIELD

    @allure.title('Авторизация с неверным паролем')
    @allure.description('При попытке авторизации с неверным паролем выходит ошибка')
    def test_courier_login_wrong_password(self, courier_creation):
        with allure.step('Создание данных для авторизации с неправильным паролем'):
            ddd = {'login': courier_creation["login"], 'password': Generator.password_generate(9)}
        with allure.step('Отправка данных для авторизации с неправильным паролем'):
            response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", json=ddd)
        with allure.step('Проверка статуса и текста ответа'):
            assert response.status_code == 404 and response.json() == Responses.COURIER_UNEXIST

    #неверный логин
    @allure.title('Авторизация с неверным логином')
    @allure.description('При попытке авторизации с неверным логином выходит ошибка')
    def test_courier_login_wrong_login(self, courier_creation):
        with allure.step('Создание данных для авторизации с неправильным логином'):
            ddd = {'login': Generator.login_generate(9), 'password': courier_creation["password"]}
        with allure.step('Отправка данных для авторизации с неправильным логином'):
            response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", json=ddd)
        with allure.step('Проверка статуса и текста ответа'):
            assert response.status_code == 404 and response.json() == Responses.COURIER_UNEXIST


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
        response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", json=courier_authorization)
        courier_id = response.json()["id"]
        assert response.status_code == 200 and courier_id != ""

    # если авторизоваться под несуществующим пользователем, запрос возвращает ошибку;
    @allure.title('Авторизация несуществующего пользователя')
    @allure.description('При попытке авторизации несуществующего пользователя выходит ошибка')
    def test_courier_login_authorization_unexist_error(self):
        login_data = {"login": Generator.login_generate(10), "password": Generator.password_generate(10)}#        response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", json=login_data)
        response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", json=login_data)
        assert response.status_code == 404 and response.json() == Responses.COURIER_UNEXIST

    #система вернёт ошибку, если неправильно указать логин или пароль;
    #если какого-то поля нет, запрос возвращает ошибку;
#    @pytest.mark.parametrize('w_data', WrongField.w_field, courier_authorization())






    @allure.title('Авторизация с пустым паролем')
    @allure.description('При попытке авторизации с пустым паролем выходит ошибка')
    #пустой пароль
    def test_courier_login_empty_password(self, courier_creation):
        ddd = {'login' : courier_creation["login"], 'password': ""}
        response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", json=ddd)
        assert response.status_code == 400 and response.json()==Responses.COURIER_EMPTY_FIELD

    @allure.title('Авторизация с пустым логином')
    @allure.description('При попытке авторизации с пустым логином выходит ошибка')
    #пустой логин
    def test_courier_login_empty_login(self, courier_creation):
        ddd = {'login': "", 'password': courier_creation["password"]}
        response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", json=ddd)
        assert response.status_code == 400 and response.json()==Responses.COURIER_EMPTY_FIELD

    #неверный пароль
    #def test_courier_login_wrong_password(self, courier_creation):
     #   ddd = {'login': courier_creation["login"], 'password': Generator.password_generate(9)}
      #  response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", json=ddd)
       # assert response.status_code == 404 and response.json() == Responses.COURIER_UNEXIST

    #неверный логин
    #def test_courier_login_wrong_login(self, courier_creation):
     #   ddd = {'login': Generator.login_generate(9), 'password': courier_creation["password"]}
      #  response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", json=ddd)
       # assert response.status_code == 404 and response.json() == Responses.COURIER_UNEXIST

        #response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", data=courier_creation)
#        ddd = {'login': courier_creation["login"], 'password': "", 'firstName': courier_creation["firstName"] }
 #       response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", data=ddd)
        #login_ddd = {'login': courier_authorization[2], 'password': ""}
        #response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", json=w_data)
  #      print(response)
   #     assert response.status_code == 400 and response.json()==Responses.COURIER_EMPTY_FIELD

    #@pytest.mark.parametrize('e_data', WrongField.e_field)
#    def test_courier_login_empty_wrong_fields(self, e_data):
#        response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_LOGIN_HANDLE}", json=e_data)
#        assert response.status_code == 400 and response.json() == Responses.COURIER_EMPTY_FIELD



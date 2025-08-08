import requests
import pytest
import allure
from data_for_registration import *
from urls import *

class TestCourierCreation:

#ПЕРВЫЙ ТЕСТ:
#курьера можно создать;
#чтобы создать курьера, нужно передать в ручку все обязательные поля;
#запрос возвращает правильный код ответа;
#успешный запрос возвращает {"ok": true};
    @allure.title('Тест создание курьера')
    @allure.description('Создание курьера при заполнении полей валидными данными')
    def test_courier_creation_positive_flow(self, courier_creation):
    #создание логина, пароля и имени курьера
    #отправление данных для регистрации курьера на ручку
        with allure.step('Отправка валидных данных для регистрации курьера'):
            response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", json=courier_creation)
    #проверка кода и тела ответа
        with allure.step('Проверка статуса и текста ответа'):
            assert response.status_code==201 and response.json()==Responses.COURIER_CREATION_SUCCESS

#ВТОРОЙ ТЕСТ
#нельзя создать двух одинаковых курьеров;
# если создать пользователя с логином, который уже есть, возвращается ошибка
    @allure.title('Тест создания двух одинаковых курьеров')
    @allure.description('При попытке создания двух одинаковых курьеров выходит ошибка')
    def test_courier_creation_double_forbidden(self, courier_authorization):
# отправление данных для регистрации курьера на ручку
        with allure.step('Отправление данных для создания второго такого же курьера'):
            response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", json=courier_authorization)
# проверка кода и тела ответа
        with allure.step('Проверка статуса и текста ответа'):
            assert response.status_code==409 and response.json()==Responses.COURIER_EXIST

#ТРЕТИЙ ТЕСТ
#если одного из полей нет, запрос возвращает ошибку;

    @allure.title('Тест создания курьера с пустым обязательным полем')
    @allure.description('Если одно из обязательных полей остается пустым, выходит сообщение об ошибке')
    @pytest.mark.parametrize('data', EmptyField.empty_field)
    def test_courier_creation_empty_field(self, data):
# отправление данных для регистрации курьера на ручку
        with allure.step('Отправка данных для регистрации курьера с одним пустым обязательным полем'):
            response = requests.post(f"{Urls.MAIN_URL}{Urls.COURIER_CREATION_HANDLE}", json=data)
# проверка кода и тела ответа
        with allure.step('Проверка статуса и текста ответа'):
            assert response.status_code==400 and response.json()==Responses.COURIER_EMPTY_FIELD

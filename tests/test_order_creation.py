import pytest
import allure
import requests
from urls import Urls
from conftest import *

class TestCreationOrder:

    @allure.feature("Создание заказа")
    @allure.story("Успешное создание заказа")
    @pytest.mark.parametrize('scooter_color', DataForOrder.scooter_color)
    def test_creation_order(self, scooter_color, order_creation):
        order_ddd = DataForOrder.data_for_order

        with allure.step('Подстановка варианта цвета'):
            order_ddd['color'] = scooter_color
        with allure.step('Отправка данных для создания заказа'):
            response = requests.post(f"{Urls.MAIN_URL}{Urls.ORDER_CREATION}", json=order_ddd)
        with allure.step('Проверка статуса и текста ответа'):
            assert response.status_code == 201 and 'track' in response.json()

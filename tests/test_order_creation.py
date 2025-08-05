import pytest
import allure
import requests
from data_for_registration import DataForOrder
from urls import Urls

class TestCreationOrder:
    @allure.title('Создание заказа')
    @allure.description('Успешное создание заказа при заполнении необходимых полей со всеми вариантами выбора цвета')
    @pytest.mark.parametrize('scooter_color', DataForOrder.scooter_color)
    def test_creation_order(self, scooter_color):
        order_ddd = DataForOrder.data_for_order
        order_ddd['color'] = scooter_color
        response = requests.post(f"{Urls.MAIN_URL}{Urls.ORDER_CREATION}", json=order_ddd)
        assert response.status_code == 201 and 'track' in response.json()
        requests.put(f"{Urls.MAIN_URL}{Urls.ORDER_CANCEL}{response.json()['track']}")

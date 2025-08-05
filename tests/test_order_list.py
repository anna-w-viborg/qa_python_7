import pytest
import allure
import requests
from urls import Urls

class TestGetOrderList:

    @allure.title('Получение списка заказов')
    @allure.description('Получение списка оформленных заказов')
    def test_get_order_list(self):
        response = requests.get(f"{Urls.MAIN_URL}{Urls.GET_ORDER_LIST}")
        assert response.status_code == 200 and 'orders' in response.json()
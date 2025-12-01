import requests
import allure

from urls import API_URLS


class TestOrderList:
    @allure.title(
        "Получение списка заказов: успешный ответ 200 и поле orders со списком"
    )
    def test_get_order_list_returns_list(self):
        """GET /orders возвращает список заказов в поле orders."""
        with allure.step("Получение списка заказов через API"):
            response = requests.get(API_URLS.CREATE_ORDER_ENDPOINT)
        assert response.status_code == 200

        body = response.json()
        assert "orders" in body
        assert isinstance(body["orders"], list)
import pytest
import requests
import allure

from urls import API_URLS
from data import ORDER_BASE_PAYLOAD


class TestCreateOrder:
    @allure.title("Создание заказа с разными вариантами цвета возвращает 201 и track")
    @pytest.mark.parametrize(
        "colors",
        [
            ["BLACK"],
            ["GREY"],
            ["BLACK", "GREY"],
            [],
        ],
    )
    def test_create_order_with_different_colors(self, colors):
        """
        Заказ можно создать:
        - с цветом BLACK
        - с цветом GREY
        - с обоими цветами
        - без указания цвета
        В ответе есть track.
        """
        payload = {**ORDER_BASE_PAYLOAD, "color": colors}

        with allure.step("Создание заказа через API"):
            response = requests.post(API_URLS.CREATE_ORDER_ENDPOINT, json=payload)
        assert response.status_code == 201

        body = response.json()
        assert "track" in body
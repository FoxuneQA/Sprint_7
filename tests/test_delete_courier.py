import requests
import allure

from urls import API_URLS


class TestDeleteCourier:
    @allure.title("Удаление курьера: успешный ответ 200 и ok:true")
    def test_delete_courier_success(self, courier_without_del):
        """Успешное удаление курьера возвращает ok: true."""
        courier_id = courier_without_del["id"]

        with allure.step("Удаление курьера через API"):
            response = requests.delete(
                f"{API_URLS.DELETE_COURIER_ENDPOINT}{courier_id}"
            )
        assert response.status_code == 200
        assert response.json() == {"ok": True}
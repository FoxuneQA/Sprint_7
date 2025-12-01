import random
import string

import requests
import allure

from urls import API_URLS


def generate_random_string(length: int = 10) -> str:
    """Генерирует случайную строку из строчных латинских букв."""
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for _ in range(length))


def register_new_courier_and_return_login_password():
    """Регистрирует нового курьера и возвращает его логин, пароль и имя."""

    login_pass = []

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name,
    }

    with allure.step("Создание курьера через API"):
        response = requests.post(
            API_URLS.CREATE_COURIER_ENDPOINT,
            data=payload,
        )

    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    return login_pass
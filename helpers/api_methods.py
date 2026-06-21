import allure
import requests

from data.urls import (
    BASE_URL,
    REGISTER_USER,
    DELETE_USER,
    CREATE_ORDER,
    LOGIN_USER
)


class UserMethods:

    @staticmethod
    @allure.step('Создать пользователя')
    def create_user(user_data):
        return requests.post(
            f'{BASE_URL}{REGISTER_USER}',
            json=user_data
        )

    @staticmethod
    @allure.step('Удалить пользователя')
    def delete_user(access_token):
        return requests.delete(
            f'{BASE_URL}{DELETE_USER}',
            headers={
                'Authorization': access_token
            }
        )

    @staticmethod
    @allure.step('Авторизация пользователя')
    def login_user(email, password):
        return requests.post(
            f'{BASE_URL}{LOGIN_USER}',
            json={
                'email': email,
                'password': password
            }
        )

class OrderMethods:

    @staticmethod
    @allure.step('Создать заказ')
    def create_order(ingredients, access_token=None):
        headers = {}

        if access_token:
            headers['Authorization'] = access_token

        return requests.post(
            f'{BASE_URL}{CREATE_ORDER}',
            json={
                'ingredients': ingredients
            },
            headers=headers
        )
    
import allure
import requests

from data.urls import (
    BASE_URL,
    CREATE_ORDER,
    INGREDIENTS
)


def get_ingredient_ids():
    response = requests.get(
        f'{BASE_URL}{INGREDIENTS}'
    )

    ingredients = response.json()['data']

    return [
        ingredients[0]['_id'],
        ingredients[1]['_id']
    ]


@allure.title('Создание заказа с авторизацией')
def test_create_order_authorized(create_user):
    _, access_token = create_user

    response = requests.post(
        f'{BASE_URL}{CREATE_ORDER}',
        json={
            'ingredients': get_ingredient_ids()
        },
        headers={
            'Authorization': access_token
        }
    )

    assert response.status_code == 200


@allure.title('Создание заказа без авторизации')
def test_create_order_without_authorization():
    response = requests.post(
        f'{BASE_URL}{CREATE_ORDER}',
        json={
            'ingredients': get_ingredient_ids()
        }
    )

    assert response.status_code == 200


@allure.title('Создание заказа без ингредиентов')
def test_create_order_without_ingredients():
    response = requests.post(
        f'{BASE_URL}{CREATE_ORDER}',
        json={
            'ingredients': []
        }
    )

    assert response.status_code == 400


@allure.title('Создание заказа с неверным хешем ингредиента')
def test_create_order_with_invalid_ingredient_hash():
    response = requests.post(
        f'{BASE_URL}{CREATE_ORDER}',
        json={
            'ingredients': ['invalid_hash']
        }
    )

    assert response.status_code == 400
    
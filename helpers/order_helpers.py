import allure
import requests

from data.urls import BASE_URL, INGREDIENTS


@allure.step('Получить ингредиенты')
def get_ingredient_ids():
    response = requests.get(
        f'{BASE_URL}{INGREDIENTS}'
    )

    ingredients = response.json()['data']

    return [
        ingredients[0]['_id'],
        ingredients[1]['_id']
    ]

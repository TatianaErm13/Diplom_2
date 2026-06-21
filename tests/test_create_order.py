import allure

from helpers.api_methods import OrderMethods
from helpers.order_helpers import get_ingredient_ids


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Создание заказа с авторизацией')
    def test_create_order_authorized(self, create_user):
        _, access_token = create_user

        response = OrderMethods.create_order(
            get_ingredient_ids(),
            access_token
        )

        assert response.status_code == 200

    @allure.title('Создание заказа без авторизации')
    def test_create_order_without_authorization(self):
        response = OrderMethods.create_order(
            get_ingredient_ids()
        )

        assert response.status_code == 200

    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients(self):
        response = OrderMethods.create_order([])

        assert response.status_code == 400

    @allure.title('Создание заказа с неверным хешем ингредиента')
    def test_create_order_with_invalid_ingredient_hash(self):
        response = OrderMethods.create_order(
            ['invalid_hash']
        )

        assert response.status_code == 400
        
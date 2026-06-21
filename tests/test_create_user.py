import allure

from helpers.api_methods import UserMethods
from helpers.user_generator import generate_user_data


@allure.feature('Создание пользователя')
class TestCreateUser:

    @allure.title('Создание уникального пользователя')
    def test_create_unique_user(self):
        user_data = generate_user_data()

        response = UserMethods.create_user(user_data)

        access_token = response.json()['accessToken']

        assert response.status_code == 200

        UserMethods.delete_user(access_token)

    @allure.title('Создание уже существующего пользователя')
    def test_create_existing_user(self, create_user):
        user_data, _ = create_user

        response = UserMethods.create_user(user_data)

        assert response.status_code == 403

    @allure.title('Создание пользователя без обязательного поля')
    def test_create_user_without_required_field(self):
        user_data = generate_user_data()

        del user_data['email']

        response = UserMethods.create_user(user_data)

        assert response.status_code == 403
        
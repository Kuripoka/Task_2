import allure
import pytest
import data
from methods.auth_methods import AuthMethods
from helpers import generate_user_data
from data import INVALID_REGISTER_DATA

@allure.suite("Auth")
@allure.feature("Регистрация пользователя")
class TestUserRegister:
    
    @allure.title("Регистрация нового пользователя с уникальными данными")
    def test_register_unique_user(self, cleanup_user):
        user_data = generate_user_data()
        response = AuthMethods().register_user(user_data)
        response_data = response.json()
        cleanup_user(response_data.get('accessToken'))
        
        assert (response.status_code == 200 and
                response_data.get('success') is True and
                response_data.get('user') is not None and
                response_data.get('accessToken') is not None and
                response_data.get('refreshToken') is not None and
                response_data.get('user').get('email') == user_data.get('email') and
                response_data.get('user').get('name') == user_data.get('name'))
    
    @allure.title("Ошибка при регистрации пользователя с уже существующим email")
    def test_register_duplicate_user(self, cleanup_user):
        user_data = generate_user_data()
        first_response = AuthMethods().register_user(user_data)
        cleanup_user(first_response.json().get('accessToken'))
        response = AuthMethods().register_user(user_data)
        response_data = response.json()
        
        assert (response.status_code == 403 and
                response_data.get('success') is False and
                response_data.get('message') == "User already exists")
    
    @pytest.mark.parametrize("invalid_data", list(data.INVALID_REGISTER_DATA.values()))
    @allure.title("Ошибка при регистрации пользователя с отсутствующими обязательными полями")
    def test_register_missing_field(self, invalid_data):
        response = AuthMethods().register_user(invalid_data)
        response_data = response.json()
        
        assert (response.status_code == 403 and
                response_data.get('success') is False and
                response_data.get('message') == "Email, password and name are required fields")
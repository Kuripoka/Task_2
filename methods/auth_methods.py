import requests
import allure
from urls import BASE_URL, AUTH_REGISTER, AUTH_LOGIN, AUTH_USER
from helpers import generate_user_data


class AuthMethods:

    @allure.step("Регистрация пользователя")
    def register_user(self, user_data):
        if user_data is None:
            user_data = generate_user_data()
        response = requests.post(
            f'{BASE_URL}{AUTH_REGISTER}',
            json=user_data
        )
        return response
    
    @allure.step("Логин пользователя")
    def login_user(self, email, password):
        payload = {
            'email': email,
            'password': password
        }
        response = requests.post(
            f'{BASE_URL}{AUTH_LOGIN}',
            json=payload
        )
        return response
    
    @allure.step("Удаление пользователя")
    def delete_user(self, access_token):
        headers = {
            'Authorization': access_token
        }
        response = requests.delete(
            f'{BASE_URL}{AUTH_USER}',
            headers=headers
        )
        return response
    
    @allure.step("Обновление данных пользователя")
    def update_user(self, access_token, user_data):
        headers = {
            'Authorization': access_token
        }
        response = requests.patch(
            f'{BASE_URL}{AUTH_USER}',
            json=user_data,
            headers=headers
        )
        return response
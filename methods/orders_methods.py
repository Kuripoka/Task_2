import requests
import allure
from urls import BASE_URL, ORDERS, ORDERS_ALL


class OrdersMethods:

    @allure.step("Создание заказа")
    def post_order(self, ingredients, access_token=None):
        payload = {
            "ingredients": ingredients
        }
        if access_token:
            headers = {'Authorization': access_token}
            response = requests.post(
                f'{BASE_URL}{ORDERS}',
                json=payload,
                headers=headers
            )
        else:
            response = requests.post(
                f'{BASE_URL}{ORDERS}',
                json=payload
            )
        return response
    
    @allure.step("Получение заказов пользователя")
    def get_user_orders(self, access_token):
        if access_token:
            headers = {
                'Authorization': access_token
            }
            response = requests.get(
                f'{BASE_URL}{ORDERS}',
                headers=headers
            )
        else:
            response = requests.get(f'{BASE_URL}{ORDERS}')
        return response
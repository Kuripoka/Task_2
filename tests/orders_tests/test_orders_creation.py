import allure
from methods.orders_methods import OrdersMethods
from data import INGREDIENTS, INVALID_INGREDIENT_HASH

@allure.suite("Orders")
@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth(self, create_and_delete_user):
        order_methods = OrdersMethods()
        ingredients = [INGREDIENTS["buns"][0]["_id"]]
        response = order_methods.post_order(ingredients, create_and_delete_user["accessToken"])
        response_data = response.json()
        
        assert (response.status_code == 200 and
                response_data.get("success") is True and
                response_data.get("name") is not None and
                "order" in response_data and
                response_data.get("order", {}).get("number") is not None)
    
    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self):
        order_methods = OrdersMethods()
        ingredients = [INGREDIENTS["mains"][0]["_id"]]
        response = order_methods.post_order(ingredients)
        response_data = response.json()

        assert (response.status_code == 200 and
                response_data.get("success") is True and
                response_data.get("name") is not None and
                "order" in response_data and
                response_data.get("order", {}).get("number") is not None)
    
    @allure.title("Ошибка при создании заказа без ингредиентов")
    def test_create_order_without_ingredients(self, create_and_delete_user):
        order_methods = OrdersMethods()
        ingredients = []
        response = order_methods.post_order(ingredients, create_and_delete_user["accessToken"])
        response_data = response.json()
        
        assert (response.status_code == 400 and
                response_data.get("success") is False and
                response_data.get("message") == "Ingredient ids must be provided")
    
    @allure.title("Ошибка при создании заказа с невалидным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash(self, create_and_delete_user):
        order_methods = OrdersMethods()
        ingredients = [INVALID_INGREDIENT_HASH]
        response = order_methods.post_order(ingredients, create_and_delete_user["accessToken"])
        response_data = response.json()
        
        assert (response.status_code == 400 and
                response_data.get("success") is False and
                response_data.get("message") == "One or more ids provided are incorrect")

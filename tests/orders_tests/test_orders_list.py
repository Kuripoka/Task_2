import allure
from methods.orders_methods import OrdersMethods
from data import INGREDIENTS


@allure.suite("Orders")
@allure.feature("Получение списка заказов")
class TestOrdersList:
    
    @allure.title("Получение списка заказов с авторизацией")
    def test_get_user_orders_with_auth(self, create_and_delete_user):
        order_methods = OrdersMethods()
        ingredients = [INGREDIENTS["buns"][0]["_id"]]
        order_methods.post_order(ingredients, create_and_delete_user["accessToken"])
        
        response = order_methods.get_user_orders(create_and_delete_user["accessToken"])
        response_data = response.json()
        
        assert (response.status_code == 200 and
                response_data.get("success") is True and
                "orders" in response_data and
                isinstance(response_data.get("orders"), list) and
                len(response_data.get("orders")) > 0)
    
    @allure.title("Ошибка при получении списка заказов без авторизации")
    def test_get_user_orders_without_auth(self):
        order_methods = OrdersMethods()
        response = order_methods.get_user_orders(None)
        response_data = response.json()
        
        assert (response.status_code == 401 and
                response_data.get("success") is False and
                response_data.get("message") == "You should be authorised")

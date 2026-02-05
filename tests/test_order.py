import pytest
import allure
from methods.order_methods import OrderMethods
from methods.user_methods import UserMethods
from data import ErrorMessages

class TestOrder:
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_successful(self, generate_random_user_string):
        user = UserMethods()
        ingredients = OrderMethods.get_ingredients_list()["data"]
        ingredient_ids = [ingredients[0]["_id"], ingredients[1]["_id"]]
        register_data = generate_random_user_string
        register_result = user.register(register_data)
        result = OrderMethods.create_order(ingredient_ids,register_result["response_body"]["accessToken"])
        user.delete_user(register_result["response_body"]["accessToken"])
        assert result["status_code"] == 200
        assert result["response_body"].get("success") is True
        assert "order" in result["response_body"]
        assert "number" in result["response_body"]["order"]
        assert result["response_body"]["order"]["status"] == "done"
    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_authorization_unsuccessful(self):
        ingredients = OrderMethods.get_ingredients_list()["data"]
        ingredient_ids = [ingredients[0]["_id"], ingredients[1]["_id"]]
        result = OrderMethods.create_order(ingredient_ids)
        assert result["status_code"] == 200
        assert result["response_body"].get("success") is True
        assert "order" in result["response_body"]
        assert "number" in result["response_body"]["order"]
    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients_unsuccessful(self):
        result = OrderMethods.create_order()
        assert result["status_code"] == 400
        assert result["response_body"] == ErrorMessages.missing_ingredients
    @allure.title("Создать заказ с неправильным хэшем ингридентов")
    def test_create_order_with_incorrect_ingredient_ids_unsuccessful(self):
        result = OrderMethods.create_order(["incorrect_id","incorrect_id1"])
        assert result["status_code"] == 400
        assert result["response_body"] == ErrorMessages.incorrect_ingredient_ids
    @allure.title("Получить список заказов пользователя с авторизацией")
    def test_get_all_orders_authorized_successful(self,generate_random_user_string):
        user = UserMethods()
        ingredients = OrderMethods.get_ingredients_list()["data"]
        ingredient_ids = [ingredients[0]["_id"], ingredients[1]["_id"]]
        ingredient_ids2 = [ingredients[2]["_id"], ingredients[3]["_id"]]
        register_data = generate_random_user_string
        register_result = user.register(register_data)
        OrderMethods.create_order(ingredient_ids,register_result["response_body"]["accessToken"])
        OrderMethods.create_order(ingredient_ids2,register_result["response_body"]["accessToken"])
        result = OrderMethods.get_order_list(register_result["response_body"]["accessToken"])
        user.delete_user(register_result["response_body"]["accessToken"])
        assert result["status_code"] == 200
        assert result["response_body"].get("success") is True
        assert len(result["response_body"]["orders"]) == 2
        assert result["response_body"].get("total")
        assert result["response_body"].get("totalToday")
    @allure.title("Попытка получить список заказов без авторизации")
    def test_get_all_orders_unauthorized_unsuccessful(self):
        result = OrderMethods.get_order_list()
        assert result["status_code"] == 401
        assert result["response_body"] == ErrorMessages.get_orders_unathorized

import requests
import pytest
import allure
import json
import urls
class OrderMethods():
    @allure.title("Получить список ингредиентов")
    @staticmethod
    def get_ingredients_list():
        response = requests.get(urls.INGREDIENT_URL)
        if response.status_code == 200:
            return response.json()
        else:
            print("Не удалось получить список ингредиентов")
    @allure.title("Создать заказ")
    @staticmethod
    def create_order(ingredient_ids=[],token=''):
        if token == '':
            response = requests.post(urls.ORDER_URL,data={"ingredients":ingredient_ids})
            result = {"status_code": response.status_code,
                  "response_body":response.json() if response.content else None}
            return result
        elif ingredient_ids == []:
            response = requests.post(urls.ORDER_URL)
            result = {"status_code": response.status_code,
                  "response_body":response.json() if response.content else None}
            return result
        else:
            response = requests.post(urls.ORDER_URL,data={"ingredients":ingredient_ids},
                                 headers={"Authorization":token})
            result = {"status_code": response.status_code,
                  "response_body":response.json() if response.content else None}
            return result
    @allure.title("Получить список заказов")
    @staticmethod
    def get_order_list(token =''):
        if token == '':
            response = requests.get(urls.ORDER_URL)
            result = {"status_code": response.status_code,
                  "response_body":response.json() if response.content else None}
            return result
        else:
            response = requests.get(urls.ORDER_URL,headers={'Authorization':token})
            result = {"status_code": response.status_code,
                  "response_body":response.json() if response.content else None}
            return result
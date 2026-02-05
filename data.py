import sys, os
sys.path += [os.path.dirname(os.path.dirname(__file__)) + p for p in ['', '/methods', '/tests', '/data']]
class UserData:
    register_fields = ["email","password","name"]
class ErrorMessages:
    user_already_exists = {
    "success": False,
    "message": "User already exists"
}
    missing_required_field_register = {
    "success": False,
    "message": "Email, password and name are required fields"
}
    missing_required_field_login = {
    "success": False,
    "message": "email or password are incorrect"
}
    unathorized_error = {
    "success": False,
    "message": "You should be authorised"
}
    missing_ingredients = {
    "success": False,
    "message": "Ingredient ids must be provided"
}
    incorrect_ingredient_ids = {
    "success": False,
    "message": "One or more ids provided are incorrect"
}
    get_orders_unathorized = {
    "success": False,
    "message": "You should be authorised"
}
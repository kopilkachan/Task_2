class URL:
    BASE_URL = 'https://stellarburgers.education-services.ru'
    CREATE_USER = '/api/auth/register'
    LOGIN_USER = '/api/auth/login'
    EDIT_USER = '/api/auth/user'
    CREATE_ORDER = '/api/orders'
    GET_ORDER_USER = '/api/orders'
    DELETE_USER = '/api/auth/user'

class Ingredients:
    BUN = '61c0c5a71d1f82001bdaaa6d'
    MAIN = '61c0c5a71d1f82001bdaaa6f'
    SAUCE = '61c0c5a71d1f82001bdaaa72'
    VALID = {"ingredients": [BUN, MAIN, SAUCE]}
    EMPTY = {"ingredients": []}
    INVALID_HASH = {"ingredients": ["invalidhash123"]}

class AnswerMessage:
    EX_USER = {
    "success": False,
    "message": "User already exists"
    }

    MISS_DATA_REG = {
    "success": False,
    "message": "Email, password and name are required fields"
    }

    INCOR_DATA = {
    "success": False,
    "message": "email or password are incorrect"
    }

    NO_AUTH_USER = {
    "success": False,
    "message": "You should be authorised"
    }

    NO_INGREDIENTS = {
    "success": False,
    "message": "Ingredient ids must be provided"
    }

class OrderParamData:
    ERROR_CASES = [
        (True,  Ingredients.EMPTY,        400, AnswerMessage.NO_INGREDIENTS),
        (False, Ingredients.EMPTY,        400, AnswerMessage.NO_INGREDIENTS),
        (True,  Ingredients.INVALID_HASH, 500, None),
        (False, Ingredients.INVALID_HASH, 500, None),
    ]
    
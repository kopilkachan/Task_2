import requests
from data import URL

class OrderApi:

    @staticmethod
    def create_order(payload=None, auth=None):
        headers = {}
        if auth:
            headers["Authorization"] = auth
        return requests.post(URL.BASE_URL + URL.CREATE_ORDER, headers=headers, json=payload)
    
    @staticmethod 
    def get_user_order(auth=None):
        headers = {}
        if auth:
            headers["Authorization"] = auth
        return requests.get(URL.BASE_URL + URL.CREATE_ORDER, headers=headers)
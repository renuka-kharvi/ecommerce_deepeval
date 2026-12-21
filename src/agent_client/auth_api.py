from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
import os

load_dotenv()


def auth_token():
    with sync_playwright() as p:
        api_context = p.request.new_context(base_url="http://127.0.0.1:8000/")
        payload = {
            "email": os.getenv("email"),
            "password": os.getenv("password"),
        }
        response = api_context.post(
            url="api/v1/user/login",
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        data = response.json()
        token = data.get("access_token")
        return token


# if __name__ == "__main__":
#     print(auth_token())

class AuthAPI:
    def __init__(self,request_context):
        self.request_context=request_context


    def auth_token(self):
        
        payload = {
            "email": os.getenv("email"),
            "password": os.getenv("password"),
        }
        response = self.request_context.post(
            url="api/v1/user/login",
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        data = response.json()
        token = data.get("access_token")
        return token

from playwright.sync_api import sync_playwright
from src.agent_client.auth_api import auth_token,AuthAPI



def chat_agent(prompt: str):
    token = auth_token()
    with sync_playwright() as p:
        api_context = p.request.new_context(base_url="http://127.0.0.1:8000/")
        payload = {
            "prompt": prompt,
        }
        response = api_context.post(
            url="api/v1/agent/chat",
            data=payload,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
            },
            timeout=120000
        )
        return response.json()


# if __name__ == "__main__":
#     result = chat_agent("Can I get the order list for komal.mahajan64@example.com?")
#     print(result)

class ChatAgentAPI:
    def __init__(self,request_context):
        self.request_context=request_context


    def chat_agent(self,prompt: str):
        auth=AuthAPI(self.request_context)

        token = auth.auth_token()
        payload = {
            "prompt": prompt,
        }
        response = self.request_context.post(
            url="api/v1/agent/chat",
            data=payload,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
            },
            timeout=120000
        )
        return response.json()

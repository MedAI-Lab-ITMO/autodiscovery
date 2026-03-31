from openai import OpenAI

BASE_URL = "https://openrouter.ai/api/v1"
API_KEY = "#@$%*"

def create_client():
    return OpenAI(base_url=BASE_URL, api_key=API_KEY)
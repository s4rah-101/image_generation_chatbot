import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = (
    "https://router.huggingface.co/hf-inference/models/"
    "black-forest-labs/FLUX.1-schnell"
)

headers = {
    "Authorization": f"Bearer {os.getenv('HF_TOKEN')}"
}

def generate_image(prompt):

    response = requests.post(
        API_URL,
        headers=headers,
        json={"inputs": prompt}
    )

    print("Status Code:", response.status_code)

    if response.status_code != 200:
        print("Error Response:")
        print(response.text)
        raise Exception(response.text)

    return response.content
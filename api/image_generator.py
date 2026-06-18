import os
import requests
import streamlit as st

API_URL = "https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-schnell"

headers = {
    "Authorization": f"Bearer {st.secrets['HF_TOKEN']}"
}

def generate_image(prompt):

    response = requests.post(
        API_URL,
        headers=headers,
        json={"inputs": prompt}
    )

    if response.status_code != 200:
        raise Exception(response.text)

    return response.content
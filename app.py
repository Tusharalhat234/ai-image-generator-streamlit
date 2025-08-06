import streamlit as st
import requests
from io import BytesIO
from PIL import Image, UnidentifiedImageError
import json

# Hugging Face API URL and Token
API_URL = "https://api-inference.huggingface.co/models/runwayml/stable-diffusion-v1-5"
headers = {"Authorization": "Bearer hf_YOUR_TOKEN_HERE"}

def query(payload):
    response = requests.post(API_URL, headers=headers, json=payload)
    return response

st.title("🖼️ AI Image Generator from Prompt")

prompt = st.text_input("Enter your image prompt", "")

if st.button("Generate Image"):
    if prompt.strip() == "":
        st.warning("Please enter a prompt!")
    else:
        with st.spinner("Generating Image..."):
            response = query({"inputs": prompt})

            if response.status_code == 200:
                try:
                    image = Image.open(BytesIO(response.content))
                    st.image(image, caption="Generated Image", use_column_width=True)
                except UnidentifiedImageError:
                    st.error("Received invalid image data. Please try a simpler prompt or try again later.")
            else:
                try:
                    error_json = response.json()
                    st.error(f"API Error: {error_json.get('error', 'Unknown error')}")
                except:
                    st.error(f"Unknown error occurred. Status Code: {response.status_code}")

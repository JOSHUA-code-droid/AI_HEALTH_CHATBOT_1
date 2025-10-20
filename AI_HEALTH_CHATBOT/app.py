import streamlit as st
from chatbot_logic import chatbot_response
import base64
import os

# Set page configuration (MUST be the first Streamlit command)
st.set_page_config(page_title="AI Health Assistant Chatbot", layout="wide")

# Add background image function
def set_background_image(image_path):
    if not os.path.exists(image_path):
        st.error(f"Background image not found: {image_path}")
        return
    
    with open(image_path, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode()
    
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded_string}");
            background-size: cover;
            background-attachment: fixed;
            background-blend-mode: overlay;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Set background image
set_background_image("C:/Users/joshua/Desktop/AI_HEALTH_CHATBOT/high-angle-medical-items-arrangement.jpg")

# Your app content
st.title("🩺 AI Health Assistant Chatbot")
st.write("Ask me about common symptoms and I'll try to give you basic advice.")

user_input = st.text_input("Enter your symptom:")

if st.button("Get Advice"):
    if user_input:
        response = chatbot_response(user_input)
        st.success(response)
    else:
        st.warning("Please enter a symptom to get advice.")
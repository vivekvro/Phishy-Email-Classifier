import streamlit as st
import requests
import re


st.title("Phishing Email Classifier")
st.markdown("Enter Email")

text = st.text_area("Email content",height=250,max_chars=300)

def remove_emojis(text):
    return re.sub(r"[\U00010000-\U0010ffff]", "", text)

clean_text = remove_emojis(text)

if st.button("Submit"):
    if not clean_text.strip():
        st.warning("Email required")
        st.stop()

    with st.spinner("Analyzing email..."):
        input_data = {"text": clean_text}
        try:
            response = requests.post(
                "http://127.0.0.1:8000/predict",
                json=input_data,
                timeout=10
            )

            if response.status_code == 200:
                st.success("Prediction completed")
                st.json(response.json())
            else:
                st.error(f"API error: {response.status_code}")
                st.write(response.text)

        except requests.exceptions.ConnectionError:
            st.error("❌ Could not connect to FastAPI. Make sure it's running.")

        except requests.exceptions.Timeout:
            st.error("⏱️ Request timed out. Try again.")

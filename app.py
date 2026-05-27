import streamlit as st
from google import genai

# 1. Put your API key right here
client = genai.Client(api_key="AIzaSyDAUw27ivjR-5LayCg3gUkwS9shnLu93Ho")

st.title("AI-Powered Resume Analyzer")

# 2. User inputs the resume text
text = st.text_area("Paste Resume Content Here:", height=300)

# 3. The API call is hidden safely behind this button
if st.button("Generate Gemini Report"):
    if not text.strip():
        st.warning("Please paste some resume text first!")
    else:
        with st.spinner("Gemini is analyzing..."):
            try:
                prompt = f"Analyze this resume and provide a detailed report:\n\n{text}"
                
                # The client uses the API key you provided above
                response = client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=prompt
                )
                
                st.subheader("Gemini Analysis Report")
                st.markdown(response.text)
                
            except Exception as e:
                st.error("⚠️ Free tier rate limit reached. Please wait a minute before trying again.")
                print(f"Error: {e}")
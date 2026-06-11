import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Working model
model = genai.GenerativeModel("models/gemini-2.5-flash")

# UI
st.title("🚀 Smart AI Code Reviewer")
st.caption("Bug Finder • Review • Docs • Test Cases (Optimized)")

code = st.text_area("Paste your Python code here", height=250)

def ask_ai(prompt):
    response = model.generate_content(prompt)
    return response.text

if st.button("Analyze Code"):
    if code.strip() == "":
        st.warning("Please enter code first")
    else:
        st.info("AI analyzing your code... ⏳ (single request to avoid quota error)")

        prompt = f"""
You are an expert AI coding assistant.

Analyze the following Python code and provide:

1. Bugs (if any)
2. Improvements
3. Documentation
4. Test cases

Code:
{code}
"""

        result = ask_ai(prompt)

        st.subheader("📊 AI Analysis Result")
        st.write(result)
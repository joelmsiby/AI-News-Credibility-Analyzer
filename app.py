import streamlit as st
import pickle
import re
import os
from google import genai
from google.genai.errors import ClientError
from dotenv import load_dotenv

load_dotenv()

# Load Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Load ML models
with open("model/classifier.pkl", "rb") as f:
    model = pickle.load(f)

with open("model/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# Text cleaning
def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-z\s]", "", text)
    return text

# Gemini explanation function
def explain_with_gemini(article, prediction):
    prompt = f"""
    Analyze the following news article and explain why it may be considered {prediction}.
    Also provide a short summary of the article.

    Article:
    {article}
    """
    
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=prompt
        )
        return response.text
        
    except ClientError as e:
        # Handle Rate Limits (Quota Exceeded) gracefully
        if "429" in str(e):
            return "⚠️ **AI Busy:** You are clicking too fast! Please wait 20 seconds and try again."
        # Handle Model Not Found (in case of typos)
        elif "404" in str(e):
            return "⚠️ **Configuration Error:** The AI model name is incorrect or retired."
        else:
            return f"⚠️ **AI Error:** {str(e)}"
    except Exception as e:
        return f"⚠️ **Error:** An unexpected error occurred: {str(e)}"

# Streamlit UI
st.set_page_config(page_title="AI-Powered News Credibility Analyzer")

st.title("📰 AI-Powered News Credibility Analyzer")
st.write("Detect fake or real news using AI with explainable reasoning.")

user_input = st.text_area("Enter news article text:")

if st.button("Analyze"):
    if user_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        cleaned_text = clean_text(user_input)
        vectorized_text = vectorizer.transform([cleaned_text])

        prediction = model.predict(vectorized_text)[0]
        confidence = max(model.predict_proba(vectorized_text)[0])

        label = "Fake News" if prediction == 1 else "Real News"

        if prediction == 1:
            st.error(f"🚨 {label} (Confidence: {confidence:.2f})")
        else:
            st.success(f"✅ {label} (Confidence: {confidence:.2f})")

        with st.spinner("Generating AI explanation..."):
            explanation = explain_with_gemini(user_input, label)

        st.subheader("🧠 AI Explanation & Summary")
        st.write(explanation)

        st.caption(
            "⚠️ Disclaimer: This tool provides AI-based analysis and should not be considered absolute truth."
        )

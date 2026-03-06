import streamlit as st
import google.generativeai as genai
import os

# 1. Page Configuration
st.set_page_config(page_title="Ved AI", layout="wide")

# 2. Sidebar Setup
with st.sidebar:
    # Ensure logo.png is in the same folder as this script
    st.image("logo.png", width=200)
    st.title("Ved AI")
    st.markdown("---")
    st.write("📊 My Business Projections")
    st.write("🎯 Customer Acquisition Funnel")
    st.info("⏳ 12-Day Trial Manager: Day 1/12")
    
    if st.button("💳 Payment Hub"):
        st.session_state.show_payment = True

# 3. Payment Modal Logic
if "show_payment" not in st.session_state:
    st.session_state.show_payment = False

if st.session_state.show_payment:
    st.warning("### Activate Ved AI Pro")
    st.write("Full access for ₹299/mo")
    st.markdown("[PAY VIA UPI](upi://pay?pa=poonamsuran80@okicici&pn=VedAI&am=299&cu=INR&tn=VedAI_Subscription)")
    if st.button("Close"):
        st.session_state.show_payment = False

# 4. Main Chat Logic
st.title("Welcome to Ved AI")
st.subheader("Your Personal Business Consultant")

# Configure Gemini
# NOTE: Replace 'YOUR_GEMINI_API_KEY' with your actual key if not using environment variables
api_key = "YOUR_GEMINI_API_KEY" 
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-1.5-flash')

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("Ask anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        # System instructions to detect language
        full_prompt = f"You are Ved AI, a professional business consultant. Detect the user's language and respond in that same language. Core language is English. Query: {prompt}"
        response = model.generate_content(full_prompt)
        st.markdown(response.text)
    
    st.session_state.messages.append({"role": "assistant", "content": response.text})
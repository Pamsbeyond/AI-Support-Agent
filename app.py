import streamlit as st
import requests

st.set_page_config(page_title="AI Customer Support Agent", page_icon="🤖")

st.title("🤖 24/7 AI Sales & Support Assistant")
st.caption("Powered by Google Gemini | Instant Automated Customer Replies")

API_KEY = st.secrets["GEMINI_API_KEY"]

BUSINESS_INFO = """
Business Name: BrightSmile Dental Clinic (Austin, Texas)
Working Hours: Monday to Friday, 9:00 AM - 6:00 PM. Closed on Weekends.
Services & Prices:
- Teeth Cleaning & Checkup: $99
- Teeth Whitening: $250
- Emergency Dental Care: $150
Booking Link: https://google.com
Location: 405 Congress Ave, Austin, TX.
"""

SYSTEM_PROMPT = f"""
You are a friendly, professional customer support and sales assistant for the business described below.
Answer customer questions concisely, politely, and accurately using ONLY the provided business information.
Always encourage the customer to book an appointment using the booking link if they show interest.
If they ask something not listed in the info, politely ask them to leave their email/phone so a human manager can follow up.

Business Information:
{BUSINESS_INFO}
"""

def ask_gemini(user_message):
    sub = "generativelanguage"
    host = f"{sub}.googleapis.com"
    path = "v1beta/models/gemini-3.5-flash-lite:generateContent"
    url = f"https://{host}/{path}?key={API_KEY}"

    headers = {"Content-Type": "application/json"}
    data = {
        "system_instruction": {"parts": [{"text": SYSTEM_PROMPT}]},
        "contents": [{"parts": [{"text": user_message}]}],
        "generationConfig": {"temperature": 0.3}
    }
    response = requests.post(url, headers=headers, json=data)
    result = response.json()
    if "candidates" in result:
        return result["candidates"][0]["content"]["parts"][0]["text"]
    else:
        return f"Error: {result}"

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! 👋 How can I help you today? Ask me about our services, pricing, or working hours!"}
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Type your question here..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    reply = ask_gemini(prompt)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)

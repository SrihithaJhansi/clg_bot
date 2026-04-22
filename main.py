import streamlit as st
import requests
 
# -------------------- CONFIG --------------------
N8N_WEBHOOK_URL = "https://srihithajhansi.app.n8n.cloud/webhook/0fe6fb79-f90c-4a68-b562-1ed2f0894d60"
 
st.set_page_config(page_title="Stock Analysis AI", page_icon="📈", layout="centered")
 
st.title("📈 Stock Analysis AI")
st.markdown("Ask me about stock prices, fundamentals, or market news.")
 
# -------------------- SESSION STATE --------------------
# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
 
# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
 
# -------------------- HELPER FUNCTION --------------------
def parse_n8n_response(data):
    """
    Extracts only the text content from n8n's response.
    Tries to find common keys like 'output', 'response', or 'text'.
    """
    if isinstance(data, list) and len(data) > 0:
        data = data[0]  # Get first item if n8n returns a list
   
    if isinstance(data, dict):
        # Priority list of keys your n8n workflow might use
        for key in ["output", "response", "text", "message", "result"]:
            if key in data:
                return data[key]
       
        # If no standard key found, check if it's just one key-value pair
        if len(data) == 1:
            return list(data.values())[0]
           
        # Fallback: return as a string if it's still a dict (unlikely with AI nodes)
        return str(data)
   
    return str(data)
 
# -------------------- CHAT INTERFACE --------------------
if prompt := st.chat_input("e.g. Analyze Apple stock for me"):
    # 1. Display user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
 
    # 2. Get response from n8n
    with st.chat_message("assistant"):
        with st.spinner("Analyzing market data..."):
            try:
                payload = {"query": prompt}
                response = requests.post(N8N_WEBHOOK_URL, json=payload, timeout=30)
               
                if response.status_code == 200:
                    raw_data = response.json()
                    clean_text = parse_n8n_response(raw_data)
                   
                    st.markdown(clean_text)
                    st.session_state.messages.append({"role": "assistant", "content": clean_text})
                else:
                    error_msg = f"Sorry, I encountered an error (Code: {response.status_code})."
                    st.error(error_msg)
           
            except Exception as e:
                st.error(f"Connection error: {str(e)}")
 
# -------------------- SIDEBAR --------------------
with st.sidebar:
    st.header("Settings")
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
    st.info("This bot connects directly to your n8n workflow for live stock analysis.")
 
 
 
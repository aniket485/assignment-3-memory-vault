import os
import streamlit as st
import google.generativeai as genai

# Setup page configuration
st.set_page_config(
    page_title="The Memory Vault",
    page_icon="💾",
    layout="centered"
)

# Custom Premium Styling
st.markdown(
    """
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');

    /* Global Dark Theme overrides for the entire app */
    html, body, [class*="css"], .stApp {
        font-family: 'Plus Jakarta Sans', 'Outfit', sans-serif;
    }
    
    [data-testid="stAppViewContainer"], .stApp, .main {
        background-color: #0b0f19 !important;
        background-image: 
            radial-gradient(at 10% 20%, rgba(99, 102, 241, 0.1) 0px, transparent 50%),
            radial-gradient(at 90% 80%, rgba(168, 85, 247, 0.1) 0px, transparent 50%) !important;
        color: #f1f5f9 !important;
    }

    /* Streamlit top header adjustment */
    [data-testid="stHeader"], header {
        background-color: rgba(11, 15, 25, 0.6) !important;
        backdrop-filter: blur(8px) !important;
        -webkit-backdrop-filter: blur(8px) !important;
        border-bottom: 1px solid rgba(255, 255, 255, 0.05) !important;
    }

    /* Gradient header layout with solid premium dark purple-indigo gradient background */
    .header-container {
        background: linear-gradient(135deg, #1e1b4b 0%, #312e81 100%);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 24px;
        padding: 2.5rem;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 20px 40px -15px rgba(0, 0, 0, 0.6);
        animation: fadeInDown 0.8s ease-out;
    }

    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-15px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .vault-icon {
        font-size: 3.5rem;
        margin-bottom: 0.75rem;
        display: inline-block;
        filter: drop-shadow(0 0 15px rgba(99, 102, 241, 0.6));
        animation: pulseIcon 3s infinite ease-in-out;
    }

    @keyframes pulseIcon {
        0%, 100% { transform: scale(1); filter: drop-shadow(0 0 15px rgba(99, 102, 241, 0.6)); }
        50% { transform: scale(1.08); filter: drop-shadow(0 0 25px rgba(139, 92, 246, 0.8)); }
    }

    .header-title {
        background: linear-gradient(90deg, #ffffff 0%, #e9d5ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Outfit', sans-serif;
        font-size: 2.8rem;
        font-weight: 800;
        margin: 0;
        letter-spacing: -0.5px;
    }

    .header-subtitle {
        color: #e2e8f0;
        font-size: 1.1rem;
        margin-top: 0.5rem;
        margin-bottom: 0px;
        font-weight: 400;
        opacity: 0.9;
    }

    /* Sidebar Custom Styling */
    section[data-testid="stSidebar"] {
        background-color: #070a13 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05) !important;
    }

    section[data-testid="stSidebar"] .stMarkdown h1, 
    section[data-testid="stSidebar"] .stMarkdown h2, 
    section[data-testid="stSidebar"] .stMarkdown h3 {
        color: #c084fc !important;
        font-family: 'Outfit', sans-serif;
    }

    /* Stats Card for Sidebar */
    .sidebar-metric {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 12px;
        padding: 1.25rem 1rem;
        text-align: center;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
    }

    .sidebar-metric .count {
        font-size: 2.2rem;
        font-weight: 800;
        color: #818cf8;
        font-family: 'Outfit', sans-serif;
        line-height: 1;
    }

    .sidebar-metric .label {
        font-size: 0.7rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 0.5rem;
    }

    /* Glowing Vault Status Badge */
    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: rgba(99, 102, 241, 0.1);
        border: 1px solid rgba(99, 102, 241, 0.25);
        color: #a5b4fc;
        padding: 4px 12px;
        border-radius: 50px;
        font-size: 0.8rem;
        font-weight: 600;
        margin-top: 0.75rem;
    }

    .pulse-dot {
        width: 8px;
        height: 8px;
        background-color: #34d399;
        border-radius: 50%;
        box-shadow: 0 0 0 0 rgba(52, 211, 153, 0.7);
        animation: pulseDot 1.6s infinite;
    }

    @keyframes pulseDot {
        0% {
            transform: scale(0.95);
            box-shadow: 0 0 0 0 rgba(52, 211, 153, 0.7);
        }
        70% {
            transform: scale(1);
            box-shadow: 0 0 0 6px rgba(52, 211, 153, 0);
        }
        100% {
            transform: scale(0.95);
            box-shadow: 0 0 0 0 rgba(52, 211, 153, 0);
        }
    }
    
    .pulse-dot.error {
        background-color: #f87171;
        box-shadow: 0 0 0 0 rgba(248, 113, 113, 0.7);
        animation: pulseDotError 1.6s infinite;
    }
    
    @keyframes pulseDotError {
        0% {
            transform: scale(0.95);
            box-shadow: 0 0 0 0 rgba(248, 113, 113, 0.7);
        }
        70% {
            transform: scale(1);
            box-shadow: 0 0 0 6px rgba(248, 113, 113, 0);
        }
        100% {
            transform: scale(0.95);
            box-shadow: 0 0 0 0 rgba(248, 113, 113, 0);
        }
    }

    /* Style Chat Message bubbles for premium aesthetic */
    div[data-testid="stChatMessage"] {
        border-radius: 16px !important;
        margin-bottom: 1rem !important;
        padding: 1.25rem !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
        transition: all 0.2s ease;
    }

    /* User Message custom bubble styling */
    div[data-testid="stChatMessage"][data-testid="stChatMessageUser"] {
        background: rgba(99, 102, 241, 0.12) !important;
        border: 1px solid rgba(99, 102, 241, 0.25) !important;
        border-left: 5px solid #6366f1 !important;
    }

    /* Assistant Message custom bubble styling */
    div[data-testid="stChatMessage"][data-testid="stChatMessageAssistant"] {
        background: rgba(168, 85, 247, 0.12) !important;
        border: 1px solid rgba(168, 85, 247, 0.25) !important;
        border-left: 5px solid #a855f7 !important;
    }
    
    div[data-testid="stChatMessage"]:hover {
        transform: translateY(-1px);
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3) !important;
    }

    /* Custom Input Bar Glassmorphism */
    div[data-testid="stChatInput"] {
        border-radius: 16px !important;
        background-color: rgba(15, 23, 42, 0.7) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        backdrop-filter: blur(8px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4) !important;
        transition: all 0.3s ease !important;
        margin-bottom: 1rem !important;
    }

    div[data-testid="stChatInput"]:focus-within {
        border-color: #6366f1 !important;
        box-shadow: 0 0 15px rgba(99, 102, 241, 0.3) !important;
    }

    textarea {
        color: #f1f5f9 !important;
    }

    /* Button CSS customizations */
    div.stButton > button {
        background: linear-gradient(135deg, #6366f1 0%, #4338ca 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        padding: 0.5rem 1rem !important;
        transition: all 0.2s ease-in-out !important;
        box-shadow: 0 4px 12px rgba(99, 102, 241, 0.2) !important;
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, #818cf8 0%, #4f46e5 100%) !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 16px rgba(99, 102, 241, 0.3) !important;
    }

    /* Alert / Informational box custom styling */
    div[data-testid="stAlert"] {
        background: rgba(30, 41, 59, 0.5) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        color: #e2e8f0 !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
    }
    
    /* Make standard Selectbox, inputs look premium */
    div[data-baseweb="select"] {
        background-color: rgba(15, 23, 42, 0.6) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 10px !important;
    }
    
    div[data-baseweb="input"] {
        background-color: rgba(15, 23, 42, 0.6) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 10px !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Render Custom Beautiful Header
st.markdown(
    """
    <div class="header-container">
        <span class="vault-icon">💾</span>
        <h1 class="header-title">The Memory Vault</h1>
        <p class="header-subtitle">A stateful AI companion backed by Streamlit session memory and Gemini</p>
    </div>
    """,
    unsafe_allow_html=True
)

# Sidebar configurations
st.sidebar.markdown("<h2 style='margin-top:0;'>⚙️ Control Panel</h2>", unsafe_allow_html=True)

# 1. Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar Status Display
message_count = len(st.session_state.messages)
st.sidebar.markdown(
    f"""
    <div class="sidebar-metric">
        <div class="count">{message_count}</div>
        <div class="label">Messages in Vault</div>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown("---")

# Check for API key in environment or secrets safely
api_key = None
try:
    api_key = os.environ.get("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY")
except Exception:
    api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    # Sidebar input for API key if not set
    api_key = st.sidebar.text_input("Gemini API Key", type="password", help="Enter your Gemini API Key from Google AI Studio")
    if api_key:
        st.sidebar.success("API Key applied!")
else:
    st.sidebar.markdown(
        """
        <div class="status-badge">
            <span class="pulse-dot"></span>
            Vault Connection Active
        </div>
        <br><br>
        """,
        unsafe_allow_html=True
    )

# Model selection
model_name = st.sidebar.selectbox(
    "Gemini Model",
    ["gemini-1.5-flash", "gemini-1.5-pro"],
    index=0
)

# Clear Conversation Button
st.sidebar.markdown("<div style='margin-top: 1.5rem;'></div>", unsafe_allow_html=True)
if st.sidebar.button("Wipe Vault History", use_container_width=True):
    st.session_state.messages = []
    st.rerun()

# 2. Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Ensure API key is configured
if not api_key:
    st.markdown(
        """
        <div class="status-badge" style="background: rgba(239, 68, 68, 0.1); border-color: rgba(239, 68, 68, 0.25); color: #f87171; margin-bottom: 1rem;">
            <span class="pulse-dot error"></span>
            Vault Disconnected (Key Missing)
        </div>
        """,
        unsafe_allow_html=True
    )
    st.info("Please enter your Gemini API Key in the sidebar control panel to unlock the vault.", icon="🔑")
else:
    genai.configure(api_key=api_key.strip())
    
    # 3. Modern Chat Interface
    if user_prompt := st.chat_input("Ask the Vault..."):
        # 4. Store User Messages immediately
        st.session_state.messages.append({"role": "user", "content": user_prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(user_prompt)
            
        # 5. Generate AI Response
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            
            try:
                # Prepare history for Gemini API (excluding current message)
                gemini_history = []
                for msg in st.session_state.messages[:-1]:
                    gemini_history.append({
                        "role": "user" if msg["role"] == "user" else "model",
                        "parts": [msg["content"]]
                    })
                
                # Initialize model and start chat session
                model = genai.GenerativeModel(model_name)
                chat = model.start_chat(history=gemini_history)
                
                # Stream the response
                response = chat.send_message(user_prompt, stream=True)
                
                full_response = ""
                for chunk in response:
                    full_response += chunk.text
                    response_placeholder.markdown(full_response + "▌")
                response_placeholder.markdown(full_response)
                
                # 6. Store AI Response
                st.session_state.messages.append({"role": "assistant", "content": full_response})
                st.rerun()
                
            except Exception as e:
                response_placeholder.markdown(f"**Error:** {str(e)}")
stream_response = True

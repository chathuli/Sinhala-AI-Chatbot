"""
Sri Lanka AI Chatbot - Streamlit Web Interface
Multilingual chatbot supporting Sinhala, Tamil, and English
"""

import streamlit as st
from rag import SinhalaRAG
from detect_lang import detect_language, get_language_name
import os

# Page configuration
st.set_page_config(
    page_title="Sri Lanka AI Chatbot",
    page_icon="🇱🇰",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem 0;
        background: linear-gradient(90deg, #FF8C00, #8B0000);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 5px solid #2196F3;
    }
    .bot-message {
        background-color: #f1f8e9;
        border-left: 5px solid #4CAF50;
    }
    .lang-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 15px;
        font-size: 0.85rem;
        font-weight: bold;
        margin-left: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'rag' not in st.session_state:
    st.session_state.rag = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'initialized' not in st.session_state:
    st.session_state.initialized = False

# Header
st.markdown("""
<div class="main-header">
    <h1>🇱🇰 Sri Lanka AI Chatbot</h1>
    <p>සිංහල | தமிழ் | English</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    
    st.markdown("### 📚 Knowledge Base")
    
    # Check if data directory has files
    data_dir = "data"
    if os.path.exists(data_dir):
        txt_files = [f for f in os.listdir(data_dir) if f.endswith('.txt')]
        if txt_files:
            st.success(f"✅ {len(txt_files)} documents loaded")
            with st.expander("View documents"):
                for file in txt_files:
                    st.text(f"📄 {file}")
        else:
            st.warning("⚠️ No documents found in data folder")
            st.info("Add .txt files to the 'data' folder")
    else:
        st.error("❌ Data folder not found")
    
    st.markdown("---")
    
    # Initialize button
    if st.button("🚀 Initialize Chatbot", type="primary"):
        with st.spinner("Initializing... This may take a few minutes..."):
            try:
                st.session_state.rag = SinhalaRAG()
                st.session_state.rag.setup_qa_chain()
                st.session_state.initialized = True
                st.success("✅ Chatbot initialized successfully!")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    # Clear chat button
    if st.button("🗑️ Clear Chat History"):
        st.session_state.chat_history = []
        st.rerun()
    
    st.markdown("---")
    
    # About section
    with st.expander("ℹ️ About"):
        st.markdown("""
        **Sri Lanka AI Chatbot**
        
        This chatbot uses:
        - 🤖 Google Gemini AI
        - 📚 RAG (Retrieval-Augmented Generation)
        - 🗄️ ChromaDB Vector Database
        - 🌐 Multilingual Support
        
        **Supported Languages:**
        - සිංහල (Sinhala)
        - தமிழ் (Tamil)
        - English
        
        **Research Gap:**
        First LLM+RAG system with Sri Lankan domain knowledge in native Sinhala, supporting all three languages.
        """)

# Main chat interface
if not st.session_state.initialized:
    st.info("👈 Click 'Initialize Chatbot' in the sidebar to start")
    
    # Example questions
    st.markdown("### 💡 Example Questions")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**සිංහල**")
        st.code("ශ්‍රී ලංකාව ගැන කියන්න")
        st.code("NSBM විශ්ව විද්‍යාලය කොහෙද?")
    
    with col2:
        st.markdown("**தமிழ்**")
        st.code("இலங்கை பற்றி சொல்லுங்கள்")
        st.code("NSBM பல்கலைக்கழகம் எங்கே?")
    
    with col3:
        st.markdown("**English**")
        st.code("Tell me about Sri Lanka")
        st.code("Where is NSBM University?")

else:
    # Display chat history
    for message in st.session_state.chat_history:
        if message['role'] == 'user':
            st.markdown(f"""
            <div class="chat-message user-message">
                <strong>You</strong>
                <span class="lang-badge" style="background-color: #2196F3; color: white;">
                    {message['language']}
                </span>
                <p>{message['content']}</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="chat-message bot-message">
                <strong>🤖 Bot</strong>
                <p>{message['content']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Chat input
    user_input = st.chat_input("Type your question here... ඔබේ ප්‍රශ්නය මෙතන ටයිප් කරන්න...")
    
    if user_input:
        # Detect language
        detected_lang = detect_language(user_input)
        lang_name = get_language_name(detected_lang)
        
        # Add user message to history
        st.session_state.chat_history.append({
            'role': 'user',
            'content': user_input,
            'language': lang_name
        })
        
        # Get response from RAG
        with st.spinner("Thinking... 🤔"):
            result = st.session_state.rag.query(user_input, language=detected_lang)
            
            # Add bot response to history
            st.session_state.chat_history.append({
                'role': 'bot',
                'content': result['answer']
            })
        
        # Rerun to display new messages
        st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: gray; font-size: 0.9rem;">
    🇱🇰 Built with ❤️ for Sri Lanka | Powered by Google Gemini & LangChain
</div>
""", unsafe_allow_html=True)

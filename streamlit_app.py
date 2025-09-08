import streamlit as st
import requests
import json
from datetime import datetime
from chatbot import CalChatbot

st.set_page_config(
    page_title="Cal.com Chatbot",
    page_icon="📅",
    layout="wide"
)

def initialize_chatbot():
    """Initialize chatbot in session state"""
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = CalChatbot()
    if 'messages' not in st.session_state:
        st.session_state.messages = []

def add_message(role: str, content: str):
    """Add message to chat history"""
    st.session_state.messages.append({
        "role": role, 
        "content": content,
        "timestamp": datetime.now().strftime("%H:%M:%S")
    })

def main():
    st.title("📅 Cal.com Chatbot")
    st.markdown("### Your AI-powered scheduling assistant")
    
    initialize_chatbot()
    
    # Sidebar with information
    with st.sidebar:
        st.header("Features")
        st.markdown("""
        ✅ **Book meetings**
        - Get available time slots
        - Schedule appointments
        
        ✅ **View events**
        - See your scheduled meetings
        - Check upcoming appointments
        
        ✅ **Cancel events**
        - Cancel by booking ID
        - Cancel by date/time
        
        ✅ **Reschedule events**
        - Move meetings to new times
        """)
        
        if st.button("🔄 Reset Conversation"):
            st.session_state.chatbot.reset_conversation()
            st.session_state.messages = []
            st.rerun()
    
    # Main chat interface
    st.markdown("---")
    
    # Display example prompts
    st.markdown("**Try asking:**")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📅 Book a meeting"):
            example_msg = "I want to book a meeting"
            add_message("user", example_msg)
            with st.spinner("Processing..."):
                response = st.session_state.chatbot.chat(example_msg)
                add_message("assistant", response)
            st.rerun()
    
    with col2:
        if st.button("📋 Show my events"):
            example_msg = "Show me my scheduled events"
            add_message("user", example_msg)
            with st.spinner("Processing..."):
                response = st.session_state.chatbot.chat(example_msg)
                add_message("assistant", response)
            st.rerun()
    
    with col3:
        if st.button("❌ Cancel an event"):
            example_msg = "I want to cancel an event"
            add_message("user", example_msg)
            with st.spinner("Processing..."):
                response = st.session_state.chatbot.chat(example_msg)
                add_message("assistant", response)
            st.rerun()
    
    st.markdown("---")
    
    # Chat messages display
    chat_container = st.container()
    
    with chat_container:
        for message in st.session_state.messages:
            if message["role"] == "user":
                with st.chat_message("user"):
                    st.write(f"**You** ({message['timestamp']})")
                    st.write(message["content"])
            else:
                with st.chat_message("assistant"):
                    st.write(f"**Assistant** ({message['timestamp']})")
                    st.write(message["content"])
    
    # Chat input
    user_input = st.chat_input("Type your message here...")
    
    if user_input:
        add_message("user", user_input)
        
        with st.spinner("Assistant is thinking..."):
            try:
                response = st.session_state.chatbot.chat(user_input)
                add_message("assistant", response)
            except Exception as e:
                error_msg = f"Sorry, I encountered an error: {str(e)}"
                add_message("assistant", error_msg)
        
        st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center'>
            <small>Cal.com Chatbot powered by OpenAI function calling</small>
        </div>
        """, 
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
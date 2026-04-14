import streamlit as st
from agent import agent
from dotenv import load_dotenv

load_dotenv()

st.title("Devin-like Coding Assistant")

st.write("Ask me to code, debug, or manage your project!")

if 'messages' not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg['role']).write(msg['content'])

if prompt := st.chat_input():
    st.session_state.messages.append({'role': 'user', 'content': prompt})
    st.chat_message('user').write(prompt)
    
    # Display progress with updating text
    progress_placeholder = st.empty()
    progress_placeholder.text("🤔 Analyzing your request...")
    
    try:
        progress_placeholder.text("⚙️ Processing with AI...")
        response = agent.invoke({"messages": [("user", prompt)]})
        
        progress_placeholder.text("📝 Generating response...")
        # Extract the last message from the response
        if response and "messages" in response:
            last_msg = response["messages"][-1]
            result = last_msg.content if hasattr(last_msg, 'content') else str(last_msg)
        else:
            result = "No response generated"
        
        progress_placeholder.text("✅ Response ready!")
        
    except Exception as e:
        result = f"❌ Error: {str(e)}"
        progress_placeholder.text("❌ An error occurred")
    
    st.session_state.messages.append({'role': 'assistant', 'content': result})
    st.chat_message('assistant').write(result)
    
    # Clear the progress message after a short delay
    import time
    time.sleep(1)
    progress_placeholder.empty()

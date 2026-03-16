import streamlit as st
from brain_engine import initialize_brain

# 1. UI Setup
st.set_page_config(page_title="Nigerian Legal Prophet", page_icon="⚖️")
st.title("⚖️ Nigerian Legal Prophet")
st.caption("Conversational AI Assistant for Nigerian Law (Constitution, CAMA, Evidence Act)")

# 2. Initialize the Brain (Cached so it doesn't reload every click)
if "brain" not in st.session_state:
    with st.spinner("Waking up the Prophet..."):
        st.session_state.brain = initialize_brain()

# 3. Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. The Persistent Chat Box
if prompt := st.chat_input("Ask about Nigerian Law..."):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Consulting the Statutes..."):
            # Call your RAG chain
            response = st.session_state.brain.invoke({"query": prompt})
            full_response = response["result"]
            
            # Display response
            st.markdown(full_response)
            
            # Show citations in an expander for a clean look
            with st.expander("View Legal Citations"):
                for doc in response["source_documents"]:
                    st.write(f"📖 {doc.metadata.get('source', 'Unknown')} - Page {doc.metadata.get('page', 'N/A')}")
    
    # Save to history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
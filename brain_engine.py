import os
# NEW: Ensure ChatHuggingFace is in your imports
from langchain_huggingface import HuggingFaceEndpoint, HuggingFaceEmbeddings, ChatHuggingFace
from langchain_community.vectorstores import Chroma
from langchain_classic.chains import RetrievalQA
import streamlit as st

token = os.getenv("HUGGINGFACEHUB_API_TOKEN") or st.secrets.get("HUGGINGFACEHUB_API_TOKEN")

if not token:
    st.error("Hugging Face Token not found! Add it to Streamlit Secrets.")
else:
    os.environ["HUGGINGFACEHUB_API_TOKEN"] = token

def initialize_brain():
    # A. Access the Memory (Temporal Lobe)
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_db = Chroma(persist_directory="./legal_brain_db", embedding_function=embeddings)
    
    # B. Access the Reasoning (Prefrontal Cortex)
    # 1. Define the base endpoint
    llm_base = HuggingFaceEndpoint(
        repo_id="meta-llama/Meta-Llama-3-8B-Instruct", 
        task="text-generation", # LangChain needs this internally...
        max_new_tokens=512,
        temperature=0.1 
    )

    # 2. THE FIX: Wrap it for 'Conversational' support (Novita Requirement)
    # This automatically handles the "text-generation" -> "conversational" switch
    llm = ChatHuggingFace(llm=llm_base)

    # C. The Neural Link: Connecting Memory to Reasoning
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vector_db.as_retriever(search_kwargs={"k": 3}),
        return_source_documents=True 
    )
    
    return qa_chain

# --- EXECUTION ---
if __name__ == "__main__":
    brain = initialize_brain()
    question = "According to the 1999 Constitution, what are the requirements to be President of Nigeria?"
    
    # Using .invoke() is the 2026 standard over calling the object directly
    response = brain.invoke({"query": question})
    
    print("\n--- THE LEGAL PROPHET SPEAKS ---")
    print(response["result"])
    
    print("\n--- VERIFICATION (SOURCES) ---")
    for doc in response["source_documents"]:
        print(f"CITED: {doc.metadata.get('source', 'Unknown')} - Page {doc.metadata.get('page', 'N/A')}")
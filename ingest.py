# ==========================================================
# APPLIED AI ENGINEERING LOG: PROJECT 1 (LEGAL PROPHET)
# PHASE: NEURAL INGESTION (Building the Temporal Lobe)
# ==========================================================

import os
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

def start_ingestion():
    # 1. THE SENSES: Scanning the 'data' folder
    print("--- Phase 1: Scanning Data Folder ---")
    data_path = "data"
    documents = []
    
    for file in os.listdir(data_path):
        if file.endswith(".pdf"):
            print(f"Reading: {file}...")
            # Using PyMuPDFLoader because it handles complex Nigerian legal 
            # formatting better than standard PDF readers.
            loader = PyMuPDFLoader(os.path.join(data_path, file))
            documents.extend(loader.load())

    # 2. THE SYNAPSES: Chunking the text
    # Interview Tip: We use 1000 chars because legal clauses are often long. 
    # Too small = loses meaning. Too large = AI gets confused.
    print(f"\n--- Phase 2: Splitting into Chunks ({len(documents)} pages found) ---")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, 
        chunk_overlap=150
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Created {len(chunks)} neural chunks.")

    # 3. THE MEMORY BANK: Embedding and Vector Storage
    # We use 'all-MiniLM-L6-v2'. It's a lightweight, high-speed 
    # mathematical model that turns English into 384-dimensional vectors.
    print("\n--- Phase 3: Building Vector Database (Temporal Lobe) ---")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # This creates a folder called 'legal_brain_db'. 
    # This IS the brain's long-term memory.
    vector_db = Chroma.from_documents(
        documents=chunks, 
        embedding=embeddings, 
        persist_directory="./legal_brain_db"
    )
    print("\nSUCCESS: Temporal Lobe is online and saved to 'legal_brain_db/'")

if __name__ == "__main__":
    start_ingestion()
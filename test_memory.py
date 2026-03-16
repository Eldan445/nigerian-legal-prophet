# ==========================================================
# APPLIED AI ENGINEERING LOG: PROJECT 1 (LEGAL PROPHET)
# PHASE: NEURAL RETRIEVAL TEST (Checking the Temporal Lobe)
# ==========================================================

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# 1. INITIALIZE: We tell the code where our "Memory" is stored.
# INTERVIEW TIP: We use the exact same embedding model we used during ingestion
# so the "math" matches perfectly.
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# 2. CONNECT: Opening the database we built in Step 1.
db = Chroma(persist_directory="./legal_brain_db", embedding_function=embeddings)

# 3. TEST QUERY: We aren't asking the AI yet; we are asking the DATABASE.
# We want to see if it can find the right page of the law.
query = "What does the constitution say about the right to life?"

# We ask for the top 2 most relevant "chunks" of law.
docs = db.similarity_search(query, k=2)

print("\n--- BRAIN MEMORY TEST ---")
for i, doc in enumerate(docs):
    print(f"\n[Result {i+1}] Source: {doc.metadata['source']}")
    print(f"Content Snippet: {doc.page_content[:200]}...")

# ==========================================================
# WHY THIS MATTERS:
# If this works, it proves our Applied AI system can "read" 
# and "find" information without the AI hallucinating.
# ==========================================================
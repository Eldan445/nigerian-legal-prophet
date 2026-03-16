# Project 1: The Legal Prophet (Nigerian Law)
### Role: Applied AI Engineer | Architecture: Brain (Temporal Lobe)

## 📌 Overview
An AI-powered legal assistant that utilizes **Retrieval-Augmented Generation (RAG)** to provide answers grounded in the 1999 Nigerian Constitution and CAMA 2020.

## 🧠 Brain Architecture
- **Temporal Lobe (Memory):** ChromaDB Vector Database using `all-MiniLM-L6-v2` embeddings.
- **Prefrontal Cortex (Reasoning):** Meta-Llama-3-8B-Instruct (via Hugging Face).
- **Senses (Input):** PyMuPDF for high-fidelity legal text extraction.

## 🛠️ Skills Demonstrated
- **Vector Space Engineering:** Semantic search vs. Keyword search.
- **Grounded AI:** Hallucination control via low-temperature deterministic outputs.
- **Explainable AI (XAI):** Source-tracing for every generated legal response.
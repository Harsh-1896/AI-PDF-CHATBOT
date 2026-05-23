# 🚀 AI PDF Chatbot using RAG + Ollama

A simple AI-powered PDF chatbot that can answer questions from uploaded PDF documents using Retrieval-Augmented Generation (RAG).

---

## 🔥 Features

- PDF text extraction
- Text chunking
- Embedding generation
- FAISS vector database
- Context retrieval
- Local LLM inference using Ollama + Llama3

---

## 🛠 Tech Stack

- Python
- FAISS
- Sentence Transformers
- Ollama
- Llama3
- PyPDF

---

## 📌 Workflow

PDF  
↓  
Text Chunking  
↓  
Embeddings  
↓  
FAISS Vector DB  
↓  
Relevant Context Retrieval  
↓  
Ollama + Llama3  
↓  
AI Answer
## 📷 Demo

### Project Output

![Demo](demo.png)

### Workflow Diagram

![Workflow](workflow.png)

---

## ▶️ How to Run

### 1. Install Requirements

```bash
pip install -r requirements.txt
```

### 2. Install Ollama

Download:
https://ollama.com/download

### 3. Run Llama3

```bash
ollama run llama3
```

### 4. Run Project

```bash
python main.py
```

---

## 🚀 Future Improvements

- Streamlit UI
- Multi-PDF support
- Chat memory
- Faster retrieval
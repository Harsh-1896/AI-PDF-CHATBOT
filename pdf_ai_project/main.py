from pypdf import PdfReader
import numpy as np
import requests
import faiss
from sentence_transformers import SentenceTransformer

# ==============================
# LOAD EMBEDDING MODEL
# ==============================

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Model loaded successfully!\n")

# ==============================
# READ PDF
# ==============================

pdf_path = r"C:\Users\harsh\OneDrive\Desktop\code\pdf_ai_project\p.pdf"

reader = PdfReader(pdf_path)

text = ""

for page in reader.pages:

    page_text = page.extract_text()

    if page_text:
        text += page_text + "\n"

# Check if PDF has readable text
if not text.strip():

    print("PDF has no readable text!")
    exit()

print("PDF Loaded Successfully!\n")

# ==============================
# SPLIT INTO CHUNKS
# ==============================

chunk_size = 300

chunks = [
    text[i:i + chunk_size]
    for i in range(0, len(text), chunk_size)
]

print(f"Total Chunks Created: {len(chunks)}\n")

# ==============================
# CREATE EMBEDDINGS
# ==============================

print("Creating embeddings...\n")

chunk_embeddings = model.encode(
    chunks,
    convert_to_numpy=True
)

# Normalize embeddings
faiss.normalize_L2(chunk_embeddings)

# ==============================
# CREATE FAISS VECTOR DATABASE
# ==============================

dimension = chunk_embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)

index.add(chunk_embeddings)

print("FAISS Vector Database Ready!\n")

# ==============================
# CHAT LOOP
# ==============================

while True:

    question = input("\nAsk something (type 'exit' to quit): ")

    if question.lower() == "exit":
        print("\nGoodbye!")
        break

    # ==============================
    # CONVERT QUESTION TO EMBEDDING
    # ==============================

    question_embedding = model.encode(
        [question],
        convert_to_numpy=True
    )

    faiss.normalize_L2(question_embedding)

    # ==============================
    # SEARCH SIMILAR CHUNKS
    # ==============================

    distances, indices = index.search(question_embedding, k=5)

    # ==============================
    # BUILD CONTEXT
    # ==============================

    context = ""

    print("\nTop Matching Chunks:\n")

    for idx in indices[0]:

        print(f"Chunk Index: {idx}")

        context += chunks[idx] + "\n"

    # ==============================
    # CREATE PROMPT
    # ==============================

    prompt = f"""
You are a smart PDF assistant.

Answer ONLY from the provided context.

Rules:
- Give short and clear answers.
- If asked for differences, use bullet points.
- If answer is not available, say:
"I don't know based on the given PDF."

Context:
{context}

Question:
{question}

Answer:
"""

    # ==============================
    # SEND REQUEST TO OLLAMA
    # ==============================

    try:

        print("\nSending request to Ollama...\n")

        response = requests.post(
            "http://127.0.0.1:11434/api/generate",
            json={
                "model": "llama3:latest",
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )

        # ==============================
        # CHECK RESPONSE
        # ==============================

        print("Status Code:", response.status_code)

        if response.status_code != 200:

            print("\nServer Error!")
            print(response.text)

            continue

        result = response.json()

        # ==============================
        # PRINT ANSWER
        # ==============================

        print("\n==============================")
        print("ANSWER")
        print("==============================\n")

        print(result["response"])

    except Exception as e:

        print("\n==============================")
        print("ERROR OCCURRED")
        print("==============================\n")

        print(e)
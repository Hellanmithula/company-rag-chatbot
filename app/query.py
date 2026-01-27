import os
import pickle
import faiss
import re
from sklearn.feature_extraction.text import TfidfVectorizer

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data")
VECTORSTORE_PATH = os.path.join(BASE_DIR, "vectorstore")


os.makedirs(VECTORSTORE_PATH, exist_ok=True)

# -------- Helper Functions --------
def clean_text(text):
    patterns = [
        r'Cookie Policy', r'Safe Harbour Provision', r'Site Map',
        r'Modern Slavery Statement', r'©.*', r'Select Country/region'
    ]
    for p in patterns:
        text = re.sub(p, '', text, flags=re.I)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def split_into_chunks(text, chunk_size=500, overlap=50):
    sentences = re.split(r'(?<=[.!?])\s', text)
    chunks = []
    current_chunk = ""
    for sentence in sentences:
        if len(current_chunk) + len(sentence) <= chunk_size:
            current_chunk += sentence + " "
        else:
            chunks.append(current_chunk.strip())
            current_chunk = sentence[-overlap:] + " "
    if current_chunk:
        chunks.append(current_chunk.strip())
    return chunks

def two_words_answer(answer):
    words = re.findall(r'\b\w+\b', answer)
    stop_words = {"the", "and", "of", "in", "for", "is", "to", "with"}
    keywords = [w for w in words if w.lower() not in stop_words]
    return " ".join(keywords[:2]).capitalize() + "." if keywords else answer

def find_best_chunk(query, chunks, indices):
    query_words = set(query.lower().split())
    for idx in indices:
        chunk_words = set(chunks[idx].lower().split())
        if query_words & chunk_words:
            return re.split(r'[.!?]\s', chunks[idx])[0]
    return re.split(r'[.!?]\s', chunks[indices[0]])[0]

# -------- Load or Ingest --------
if os.path.exists(os.path.join(VECTORSTORE_PATH, "chunks.pkl")):
    # Load existing vectorstore
    with open(os.path.join(VECTORSTORE_PATH, "chunks.pkl"), "rb") as f:
        chunks = pickle.load(f)
    with open(os.path.join(VECTORSTORE_PATH, "vectorizer.pkl"), "rb") as f:
        vectorizer = pickle.load(f)
    index = faiss.read_index(os.path.join(VECTORSTORE_PATH, "faiss.index"))
    print("✅ Loaded existing vectorstore.")
else:
    # Ingest data
    print("🔹 Ingesting data...")
    documents = []
    for filename in os.listdir(DATA_PATH):
        if filename.endswith(".txt"):
            with open(os.path.join(DATA_PATH, filename), "r", encoding="utf-8") as f:
                documents.append(clean_text(f.read()))
    chunks = []
    for doc in documents:
        chunks.extend(split_into_chunks(doc))
    chunks = [c for c in chunks if len(c.split()) > 5]

    vectorizer = TfidfVectorizer(stop_words="english")
    X = vectorizer.fit_transform(chunks)
    vectors = X.toarray().astype("float32")
    index = faiss.IndexFlatL2(vectors.shape[1])
    index.add(vectors)

    # Save vectorstore
    faiss.write_index(index, os.path.join(VECTORSTORE_PATH, "faiss.index"))
    with open(os.path.join(VECTORSTORE_PATH, "chunks.pkl"), "wb") as f:
        pickle.dump(chunks, f)
    with open(os.path.join(VECTORSTORE_PATH, "vectorizer.pkl"), "wb") as f:
        pickle.dump(vectorizer, f)
    print("✅ Ingestion complete.")

# -------- Interactive Query --------
print("\n🔹 OFFLINE RAG SYSTEM READY")
while True:
    query = input("💬 Ask a question (or type exit): ").strip()
    if query.lower() == "exit":
        print("👋 Exiting...")
        break

    cleaned_query = query.lower().replace("two words", "").strip()
    query_vector = vectorizer.transform([cleaned_query]).toarray().astype("float32")
    distances, indices = index.search(query_vector, 3)
    answer = find_best_chunk(cleaned_query, chunks, indices[0])

    if "two words" in query.lower():
        answer = two_words_answer(answer)

    print("\n📚 Answer:\n", answer)

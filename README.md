# 🧠 Company RAG Chatbot (Offline)

An **offline Retrieval-Augmented Generation (RAG) chatbot** that answers questions about companies using their documents.

This project uses **TF-IDF embeddings + FAISS vector search** to retrieve the most relevant company information and return concise answers — **without any paid APIs or internet usage**.

---

## 🚀 Features

- 📄 Reads company data from text files  
- ✂ Splits documents into chunks  
- 🔎 Converts text into TF-IDF vectors  
- 🧠 Stores embeddings in a FAISS vector database  
- 💬 Answers user questions using semantic search  
- ⚡ Fully offline — no OpenAI or external APIs required  

---

## 📁 Project Structure

```
company-rag-chatbot/
│
├── app/
│   └── query.py          # Main chatbot script
│
├── data/                 # Company text files
│   ├── infosys.txt
│   ├── tcs.txt
│   └── claysys.txt
│
├── vectorstore/          # Auto-created FAISS database (ignored in git)
│
├── requirements.txt
└── README.md
```

---

## 🛠 Installation

### 1️⃣ Clone the repository

```bash
git clone # 🧠 Company RAG Chatbot (Offline)

An **offline Retrieval-Augmented Generation (RAG) chatbot** that answers questions about companies using their documents.

This project uses **TF-IDF embeddings + FAISS vector search** to retrieve the most relevant company information and return concise answers — **without any paid APIs or internet usage**.

---

## 🚀 Features

- 📄 Reads company data from text files  
- ✂ Splits documents into chunks  
- 🔎 Converts text into TF-IDF vectors  
- 🧠 Stores embeddings in a FAISS vector database  
- 💬 Answers user questions using semantic search  
- ⚡ Fully offline — no OpenAI or external APIs required  

---

## 📁 Project Structure

```
company-rag-chatbot/
│
├── app/
│   └── query.py          # Main chatbot script
│
├── data/                 # Company text files
│   ├── infosys.txt
│   ├── tcs.txt
│   └── claysys.txt
│
├── vectorstore/          # Auto-created FAISS database (ignored in git)
│
├── requirements.txt
└── README.md
```

---

## 🛠 Installation

### 1️⃣ Clone the repository

```bash
git clone # 🧠 Company RAG Chatbot (Offline)

An **offline Retrieval-Augmented Generation (RAG) chatbot** that answers questions about companies using their documents.

This project uses **TF-IDF embeddings + FAISS vector search** to retrieve the most relevant company information and return concise answers — **without any paid APIs or internet usage**.

---

## 🚀 Features

- 📄 Reads company data from text files  
- ✂ Splits documents into chunks  
- 🔎 Converts text into TF-IDF vectors  
- 🧠 Stores embeddings in a FAISS vector database  
- 💬 Answers user questions using semantic search  
- ⚡ Fully offline — no OpenAI or external APIs required  

---

## 📁 Project Structure

```
company-rag-chatbot/
│
├── app/
│   └── query.py          # Main chatbot script
│
├── data/                 # Company text files
│   ├── infosys.txt
│   ├── tcs.txt
│   └── claysys.txt
│
├── vectorstore/          # Auto-created FAISS database (ignored in git)
│
├── requirements.txt
└── README.md
```

---

## 🛠 Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Hellanmithula/company-rag-chatbot.git
cd company-rag-chatbot
```

### 2️⃣ Create virtual environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Chatbot

```bash
cd app
python query.py
```

On first run, the system will automatically create the vector database.

---

## 💬 Example Questions

Try asking:

```
tell about infosys
where is tcs located
two words about claysys
what services does infosys provide
```

Type **exit** to stop the chatbot.

---

## 🧩 How It Works

1. Company documents are loaded from the **data/** folder  
2. Text is split into smaller chunks  
3. TF-IDF converts text into numerical vectors  
4. FAISS stores and searches vectors efficiently  
5. The most relevant chunk is returned as the answer  

This method is called **Retrieval-Augmented Generation (RAG)**.

---

## 📦 Requirements

```
faiss-cpu
scikit-learn
numpy
```

---

## 👩‍💻 Author

Built as an **AI/ML academic project** demonstrating a practical RAG chatbot using vector databases.

---

## ⭐ Future Improvements

- Add FastAPI backend  
- Add web interface  
- Use sentence embeddings for better accuracy  
- Add multi-document upload  

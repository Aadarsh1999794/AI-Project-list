# 📄 Chat with PDF using Groq + RAG

A Retrieval-Augmented Generation (RAG) application that lets you upload any PDF and chat with its contents using **Groq-powered Large Language Models**.

Instead of relying on the model's memory, the application retrieves the most relevant sections from the uploaded document and generates accurate, context-aware answers with page citations.

---

## 🚀 Features

- 📂 Upload any PDF document
- 💬 Ask questions in natural language
- 📖 Context-aware answers from the document
- 📍 Page citations for every response
- 🚫 No hallucinations—responds when information isn't available
- 🧠 Semantic search using vector embeddings
- ⚡ Lightning-fast inference with Groq LLMs
- 🗂️ ChromaDB vector database
- 🔄 Modular Retrieval-Augmented Generation (RAG) pipeline

---

## 🏗️ Project Structure

```
.
├── chunk.py                 # Split PDF into text chunks
├── embeddings.py            # Generate embeddings
├── index.py                 # Create & store vector database
├── rag.py                   # Retrieval pipeline
├── rerank.py                # Re-rank retrieved chunks
├── pdf_chat.py              # Main chatbot application
├── Single_tool_call.py      # Groq Tool Calling Example
├── Multiple_tools_call.py   # Multi Tool Calling Example
├── chroma_db/               # Chroma Vector Database
├── requirements.txt
└── README.md
```

---

# ⚙️ RAG Workflow

```
                 PDF
                  │
                  ▼
          Extract Text
                  │
                  ▼
          Split into Chunks
                  │
                  ▼
      Generate Embeddings
                  │
                  ▼
      Store in ChromaDB
                  │
──────────────────────────────────
                  │
           User Question
                  │
                  ▼
      Generate Query Embedding
                  │
                  ▼
      Similarity Search
                  │
                  ▼
         Top-K Chunks
                  │
                  ▼
         (Optional Re-ranking)
                  │
                  ▼
     Prompt + Retrieved Context
                  │
                  ▼
           Groq LLM
                  │
                  ▼
      Answer + Page References
```

---

## 🛠️ Tech Stack

- Python
- LangChain
- Groq API
- Llama 3 / Gemma / Mixtral
- ChromaDB
- PyPDF
- Sentence Transformers
- Vector Search
- Retrieval-Augmented Generation (RAG)

---

## 📦 Installation

Clone the repository.

```bash
git clone https://github.com/Aadarsh1999794/AI-Project-list.git

cd AI_Engineering_3
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=your_groq_api_key
```

---

## ▶️ Run the Application

```bash
python pdf_chat.py
```

---

# 💬 Example

### User

> Summarize Chapter 2.

### Assistant

> Chapter 2 explains Retrieval-Augmented Generation (RAG), where relevant document chunks are retrieved using vector similarity before being passed to the language model. This improves factual accuracy and reduces hallucinations.

**Source**

- Page 12
- Page 13

---

# 📚 RAG Pipeline

1. Upload PDF
2. Extract document text
3. Split text into chunks
4. Generate embeddings
5. Store embeddings in ChromaDB
6. Convert user query into embedding
7. Retrieve Top-K similar chunks
8. (Optional) Re-rank retrieved results
9. Send context to Groq LLM
10. Generate accurate answer with citations

---

## 📈 Future Improvements

- 🌐 Streamlit / Gradio Web UI
- 📚 Multiple PDF support
- 🔎 Hybrid Search (BM25 + Vector Search)
- 🧠 Conversation Memory
- 📑 Metadata Filtering
- 🖼 OCR support for scanned PDFs
- 📄 Support DOCX, TXT & Markdown files
- 🔊 Voice-based PDF Chat

---

## 🤝 Contributing

Contributions, suggestions, and improvements are always welcome!

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

---

## ⭐ Support

If you found this project useful, consider giving it a **⭐ Star** on GitHub. It really helps!

## 👨‍💻 Author

**Aadarsh Kumar**

Learning AI Engineering by building real-world projects.

Feel free to connect and share your feedback!

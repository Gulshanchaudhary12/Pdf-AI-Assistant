# 📚 PDF AI Assistant

A smart chatbot that lets you upload any PDF and interact with it like ChatGPT — ask questions, generate notes, summaries, key points, study questions, and more. Powered by **LangChain**, **ChromaDB**, **Groq LLM**, and **Streamlit**.

---

## ✨ What You Can Do

| You Type | What Happens |
|---|---|
| `Make notes from this PDF` | 📝 Generates structured, organized notes |
| `Generate all possible questions` | ❓ Creates exam-style Q&A list |
| `Summarize the document` | 📋 Gives a full detailed summary |
| `Extract key points` | 🔑 Lists all important highlights |
| `Explain [topic] simply` | 🧑‍🏫 Explains in plain, simple language |
| Any question about content | 💬 Standard Q&A from the PDF |

Or just click the **Quick Action buttons** in the sidebar — no typing needed.

---

## 🚀 Installation

```bash
pip install streamlit langchain langchain-community langchain-chroma langchain-huggingface langchain-groq chromadb sentence-transformers python-dotenv pypdf
```

---

## ⚙️ Setup

**1. Add your Groq API key**

Create a `.env` file in the project root:
```env
GROQ_API_KEY=your_groq_api_key_here
```
Get a free key at → [console.groq.com](https://console.groq.com)

**2. Delete old ChromaDB (first run or after any errors)**
```bash
rm -rf chroma_db/        # Mac/Linux
rmdir /s /q chroma_db    # Windows
```

**3. Run the app**
```bash
streamlit run main.py
```

Open your browser at `http://localhost:8501`

---

## 🖥️ How to Use

1. Upload a PDF from the **left sidebar**
2. Click **"📥 Upload & Index"**
3. Either type your request in the chat, or click a **Quick Action** button:
   - 📝 Make Notes
   - 📋 Summarize
   - 🔑 Key Points
   - ❓ Generate Questions
   - 🧑‍🏫 Explain

The bot **automatically detects** what you want from your message — no need to select a mode manually.

---

## 🗂️ Project Structure

```
├── docs/                   # Uploaded PDFs saved here
├── chroma_db/              # Vector store (auto-created on first upload)
├── src/
│   ├── chroma.py           # Saves/adds chunks to ChromaDB
│   ├── rag_chain.py        # Builds RAG pipeline per detected mode
│   ├── rag_pipeline.py     # Script to manually re-index docs
│   └── utils/
│       ├── intent.py       # Detects user intent from message
│       ├── prompt.py       # 6 prompt templates (qa, notes, summary, etc.)
│       ├── chunking.py     # Splits PDFs into text chunks
│       └── loading.py      # Loads PDFs from docs/ folder
├── main.py                 # Streamlit UI — chat + sidebar + quick actions
├── .env                    # Your API key (never commit this)
└── requirements.txt
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Streamlit | Web UI and chat interface |
| LangChain | RAG pipeline orchestration |
| ChromaDB | Vector store for document chunks |
| HuggingFace `all-MiniLM-L6-v2` | Text embedding model |
| Groq `llama-3.1-8b-instant` | Fast LLM for generating answers |
| PyPDF | PDF text extraction |

---

## ❓ Troubleshooting

| Problem | Fix |
|---|---|
| Bot says "I couldn't find that information" | Make sure you clicked **Upload & Index** after selecting the file |
| Answers from old PDF after uploading new one | Delete `chroma_db/` folder and re-upload |
| `GROQ_API_KEY` error on startup | Check your `.env` file has the key set correctly |
| Install errors on Python 3.12+ | Run `pip install chromadb --pre` |
| App is slow on first question | Normal — embedding model downloads ~90MB on first run |

---

## 📄 License

MIT License

📚 PDF AI Assistant
A smart chatbot that lets you upload any PDF and interact with it like ChatGPT — ask questions, generate notes, summaries, key points, study questions, and more. Powered by LangChain, ChromaDB, Groq LLM, and Streamlit.

✨ What You Can Do
You TypeWhat HappensMake notes from this PDF📝 Generates structured, organized notesGenerate all possible questions❓ Creates exam-style Q&A listSummarize the document📋 Gives a full detailed summaryExtract key points🔑 Lists all important highlightsExplain [topic] simply🧑‍🏫 Explains in plain, simple languageAny question about content💬 Standard Q&A from the PDF
Or just click the Quick Action buttons in the sidebar — no typing needed.

🚀 Installation
bashpip install streamlit langchain langchain-community langchain-chroma langchain-huggingface langchain-groq chromadb sentence-transformers python-dotenv pypdf

⚙️ Setup
1. Add your Groq API key
Create a .env file in the project root:
envGROQ_API_KEY=your_groq_api_key_here
Get a free key at → console.groq.com
2. Delete old ChromaDB (first run or after any errors)
bashrm -rf chroma_db/        # Mac/Linux
rmdir /s /q chroma_db    # Windows
3. Run the app
bashstreamlit run main.py
Open your browser at http://localhost:8501

🖥️ How to Use

Upload a PDF from the left sidebar
Click "📥 Upload & Index"
Either type your request in the chat, or click a Quick Action button:

📝 Make Notes
📋 Summarize
🔑 Key Points
❓ Generate Questions
🧑‍🏫 Explain



The bot automatically detects what you want from your message — no need to select a mode manually.

🗂️ Project Structure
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

🛠️ Tech Stack
ToolPurposeStreamlitWeb UI and chat interfaceLangChainRAG pipeline orchestrationChromaDBVector store for document chunksHuggingFace all-MiniLM-L6-v2Text embedding modelGroq llama-3.1-8b-instantFast LLM for generating answersPyPDFPDF text extraction

❓ Troubleshooting
ProblemFixBot says "I couldn't find that information"Make sure you clicked Upload & Index after selecting the fileAnswers from old PDF after uploading new oneDelete chroma_db/ folder and re-uploadGROQ_API_KEY error on startupCheck your .env file has the key set correctlyInstall errors on Python 3.12+Run pip install chromadb --preApp is slow on first questionNormal — embedding model downloads ~90MB on first run
import os
import chromadb
import streamlit as st

from src.rag_chain import get_chain_for_input
from src.utils.loading import load_docs
from src.utils.chunking import split_text
from src.chroma import save_to_chroma_db
from src.utils.intent import detect_intent

DOCS_PATH = "./docs"
CHROMA_PATH = "./chroma_db"

# Mode display labels and icons
MODE_INFO = {
    "qa":        ("💬", "Q&A"),
    "notes":     ("📝", "Notes"),
    "questions": ("❓", "Questions"),
    "summary":   ("📋", "Summary"),
    "explain":   ("🧑‍🏫", "Explain"),
    "keypoints": ("🔑", "Key Points"),
}


def process_uploaded_pdfs(uploaded_files):
    """Save uploaded PDFs to docs/ and index only those new files into ChromaDB."""
    os.makedirs(DOCS_PATH, exist_ok=True)

    saved_files = []
    new_file_paths = []

    for uploaded_file in uploaded_files:
        file_path = os.path.join(DOCS_PATH, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        saved_files.append(uploaded_file.name)
        new_file_paths.append(file_path)

    # Index only newly uploaded files
    from langchain_community.document_loaders import PyPDFLoader
    new_documents = []
    for path in new_file_paths:
        loader = PyPDFLoader(path)
        new_documents.extend(loader.load())

    chunks = split_text(new_documents)
    save_to_chroma_db(chunks, CHROMA_PATH)

    return saved_files


# ── Page Config ─────────────────────────────────────────────────────────────
chromadb.api.client.SharedSystemClient.clear_system_cache()
st.set_page_config(page_title="PDF AI Assistant", layout="centered", page_icon="📚")
st.title("📚 PDF AI Assistant")
st.caption("Upload a PDF and ask anything — questions, notes, summary, key points, and more.")

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("📄 Upload PDFs")
    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True,
    )

    if uploaded_files:
        if st.button("📥 Upload & Index", use_container_width=True):
            with st.spinner("Indexing PDFs..."):
                try:
                    saved = process_uploaded_pdfs(uploaded_files)
                    st.success(f"✅ Indexed: " + ", ".join(saved))
                    if "chain_cache" in st.session_state:
                        del st.session_state["chain_cache"]
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Error: {e}")

    # Show uploaded docs
    st.divider()
    st.subheader("📂 Indexed Documents")
    os.makedirs(DOCS_PATH, exist_ok=True)
    existing_docs = [f for f in os.listdir(DOCS_PATH) if f.endswith(".pdf")]
    if existing_docs:
        for doc in sorted(existing_docs):
            st.write(f"• {doc}")
    else:
        st.caption("No PDFs uploaded yet.")

    # Quick action buttons
    st.divider()
    st.subheader("⚡ Quick Actions")
    st.caption("Click to run on your uploaded PDF:")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("📝 Make Notes", use_container_width=True):
            st.session_state["quick_action"] = "Create detailed notes from the uploaded document."
        if st.button("📋 Summarize", use_container_width=True):
            st.session_state["quick_action"] = "Give a detailed summary of the uploaded document."
        if st.button("🔑 Key Points", use_container_width=True):
            st.session_state["quick_action"] = "Extract all key points from the uploaded document."
    with col2:
        if st.button("❓ Questions", use_container_width=True):
            st.session_state["quick_action"] = "Generate all possible questions from the uploaded document."
        if st.button("🧑‍🏫 Explain", use_container_width=True):
            st.session_state["quick_action"] = "Explain the main topics of this document in simple terms."


# ── Chain cache per mode ──────────────────────────────────────────────────────
if "chain_cache" not in st.session_state:
    st.session_state["chain_cache"] = {}

def get_chain(mode):
    """Cache chain per mode so we don't rebuild on every message."""
    if not os.path.exists(CHROMA_PATH):
        return None
    if mode not in st.session_state["chain_cache"]:
        from src.rag_chain import create_rag_chain
        st.session_state["chain_cache"][mode] = create_rag_chain(mode)
    return st.session_state["chain_cache"][mode]


# ── Chat History ──────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! 👋 Upload a PDF in the sidebar, then try asking me:\n\n"
                "- `Make notes from this PDF`\n"
                "- `Give all possible questions`\n"
                "- `Summarize the document`\n"
                "- `Extract key points`\n"
                "- `Explain [any topic] simply`\n"
                "- Or just ask any question about the content!"
            ),
        }
    ]

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "mode" in msg:
            icon, label = MODE_INFO.get(msg["mode"], ("💬", "Q&A"))
            st.caption(f"{icon} Mode: {label}")

# ── Handle Quick Action ───────────────────────────────────────────────────────
user_input = st.chat_input("Ask a question, or try: 'make notes', 'summarize', 'generate questions'...")

if "quick_action" in st.session_state:
    user_input = st.session_state.pop("quick_action")

# ── Process Input ─────────────────────────────────────────────────────────────
if user_input:
    if not os.path.exists(CHROMA_PATH) or not existing_docs:
        st.warning("⚠️ Please upload and index a PDF first using the sidebar.")
    else:
        # Detect intent
        mode = detect_intent(user_input)
        icon, label = MODE_INFO.get(mode, ("💬", "Q&A"))

        # Show user message
        with st.chat_message("user"):
            st.markdown(user_input)
        st.session_state.messages.append({"role": "user", "content": user_input})

        # Generate response
        with st.chat_message("assistant"):
            st.caption(f"{icon} Detected mode: **{label}**")
            with st.spinner(f"Working on it..."):
                chain = get_chain(mode)
                if chain is None:
                    response = "Please upload a PDF first."
                else:
                    response = chain.invoke(user_input)
                st.markdown(response)
                st.caption(f"{icon} Mode: {label}")

        st.session_state.messages.append({
            "role": "assistant",
            "content": response,
            "mode": mode
        })

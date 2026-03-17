import os

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document


def save_to_chroma_db(chunks: list[Document], chroma_path: str):
    """
    Add document chunks to the Chroma vector database.
    Always adds the new chunks — never skips if DB already exists.
    """
    print(f"⚡ Indexing {len(chunks)} chunks into ChromaDB...")

    embedding_model = HuggingFaceEmbeddings(
        model_name='sentence-transformers/all-MiniLM-L6-v2'
    )

    # If DB exists, open it and add documents; otherwise create fresh
    if os.path.exists(chroma_path):
        vectorstore = Chroma(
            persist_directory=chroma_path,
            embedding_function=embedding_model
        )
        vectorstore.add_documents(chunks)
        print(f"✅ Added {len(chunks)} chunks to existing ChromaDB.")
    else:
        Chroma.from_documents(
            documents=chunks,
            embedding=embedding_model,
            persist_directory=chroma_path
        )
        print(f"✅ Created ChromaDB with {len(chunks)} chunks.")

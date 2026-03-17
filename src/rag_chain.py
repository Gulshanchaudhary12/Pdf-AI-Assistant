import os

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from src.utils.prompt import get_prompt
from src.utils.intent import detect_intent


def create_rag_chain(mode: str = "qa"):
    """
    Build and return a RAG chain for the given mode.
    """
    load_dotenv()

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = Chroma(
        persist_directory="./chroma_db",
        embedding_function=embedding_model
    )

    # Use more chunks for tasks that need broader context (notes, summary, etc.)
    k = 10 if mode in ("notes", "summary", "questions", "keypoints") else 5

    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k}
    )

    prompt = get_prompt(mode)

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.3
    )

    rag_chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain


def get_chain_for_input(user_input: str):
    """
    Detect the intent from user input and return the right RAG chain.
    """
    mode = detect_intent(user_input)
    return create_rag_chain(mode), mode

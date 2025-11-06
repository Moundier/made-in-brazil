from fastapi.responses import JSONResponse
from langchain_ollama import OllamaEmbeddings
from langchain_postgres.vectorstores import PGVector
from langchain_text_splitters import CharacterTextSplitter
from langchain_core.vectorstores import VectorStoreRetriever

from typing import Iterable
from langchain_core.documents import Document

import sys

def get_vector_store():
    try:    
        collection_name = "vector_db"
        connection = f"postgresql+psycopg://postgres:postgres@localhost:5433/{collection_name}"

        embedding_model = OllamaEmbeddings(base_url="http://localhost:11434", model="nomic-embed-text")

        vector_store = PGVector(
            embeddings=embedding_model,
            connection=connection,
            collection_name=collection_name,
            use_jsonb=True,
        )
        
        return vector_store

    except Exception as e:
        sys.stdout(e)
        raise RuntimeError(f"Could not create vector store: {e}") from e

async def rag_retrieve(query: str) -> str:
    try:
        vector_store = get_vector_store()
        results = vector_store.similarity_search(query=query, k=3)
        context = "\n\n".join([doc.page_content for doc in results])
        return context

    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)

def add_to_vectorstore(docs: Iterable[Document]):
    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(docs)

    vector_store = get_vector_store()
    vector_store.add_documents(chunks)
    return len(chunks)

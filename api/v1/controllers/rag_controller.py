from fastapi import APIRouter, Request
from app.api.v1.services.rag_service import ingest_context
from app.api.v1.services.rag_service import search_context

router = APIRouter(prefix="/rag", tags=["RAG"])

@router.post("/ingest")
async def ingest(request: Request):
    
    """ Ingest plain text into the vector store. Example body: { "text": "This is my document text." }
    """
    
    try:
        body = await request.json()
        text = body.get("text")
        if not text:
            return JSONResponse({"error": "Missing 'text' field"}, status_code=400)

        splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        docs = splitter.create_documents([text])

        vector_store = get_vector_store()
        vector_store.add_documents(docs)

        return JSONResponse({"success": True, "chunks_added": len(docs)})

    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)

def ingest_text_file(file_path: str):

    """ Reads a .txt file from the filesystem and ingests it into the vector store.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    docs = splitter.create_documents([text])

    vector_store = get_vector_store()
    vector_store.add_documents(docs)

    print(f"Ingested {len(docs)} chunks from {file_path}")


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python -m app.api.v1.controllers.rag_controller <path_to_txt>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    ingest_text_file(file_path)
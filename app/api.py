from fastapi import APIRouter, UploadFile, HTTPException
from fastapi.responses import StreamingResponse, JSONResponse
from app.rag.loader import load_text
from app.rag.chunking import semantic_chunk
from app.rag.vector_store import VectorStore
# from app.rag.retrieval import retrieve
# from app.rag.generator import generate_stream
# from app.utils.logger import logger

router = APIRouter()

vector_store = VectorStore()

# Upload route
@router.post("/upload")
async def upload(file: UploadFile):
    try:
        documents = load_text(file)
        if not documents:
            raise Exception("Empty file uploaded")
        
        text = " ".join([doc.page_content for doc in documents]).strip()
        if not text:
            text = " ".join([doc.page_content for doc in documents]).strip()

        if len(text) < 100:
            raise Exception("File is too small. Please upload a file with at least 100 characters.")
        print("input text: ", text[:100])

        chunks = semantic_chunk(documents)
        if not chunks:
            raise Exception("No chunks generated from document")
        print("chunks: ", len(chunks))

        vector_store.add(chunks)

        return {
            "status": "success",
            "message": "Indexed successfully",
            "chunks": len(chunks)
        }

    except Exception as e:
        #raise HTTPException(status_code=500, detail=str(e))
        return JSONResponse(
            status_code=500,
            content={
                "status": "error",
                "message": str(e),
                "chunks": 0
            }
        )


@router.get("/query")
def query(q: str):
    return


@router.get("/stream")
def stream(q: str):
    return
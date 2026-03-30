from langchain_chroma import Chroma
from app.rag.embeddings import get_embedding_model, get_embeddings
from app.rag.fireworksembeddings import FireworksEmbeddings
import hashlib
import time

class VectorStore:
    def __init__(self):
        #self.embedding = get_embedding_model()
        self.embedding = FireworksEmbeddings()

        self.db = Chroma(
            collection_name="rag_collection",
            embedding_function=self.embedding,
            persist_directory="./chroma_db",
            collection_metadata={"hnsw:space": "cosine"}
        )
    
    def _get_doc_id(self, doc):
        content = doc.page_content
        source = doc.metadata.get("source", "")
        return hashlib.md5((content + source).encode()).hexdigest()

    #def add(self, documents):
        #self.db.add_documents(documents)

    def add(self, documents, batch_size=50, max_retries=3):
        for i in range(0, len(documents), batch_size):
            batch = documents[i:i + batch_size]
            ids = [self._get_doc_id(doc) for doc in batch]

            for attempt in range(max_retries):
                try:
                    self.db.add_documents(batch, ids=ids)
                    break
                except Exception as e:
                    print(f"Retry {attempt+1} failed: {e}")
                    time.sleep(2 ** attempt)
            else:
                raise Exception(f"Failed to index batch starting at {i}")
        
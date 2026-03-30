from langchain_text_splitters import RecursiveCharacterTextSplitter

def semantic_chunk(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    return splitter.split_documents(documents)
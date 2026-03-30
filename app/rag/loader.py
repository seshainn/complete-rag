from langchain_community.document_loaders import TextLoader
import tempfile

def load_text(file):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(file.file.read())
        tmp_path = tmp.name

    loader = TextLoader(tmp_path)
    documents = loader.load()

    return documents  # return Document objects (better for pipeline)
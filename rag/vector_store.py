from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

def create_vector_store(chunks):
    # SAFETY CHECK
    if not chunks or len(chunks) == 0:
        return None

    vectorstore = FAISS.from_documents(chunks, embedding_model)
    return vectorstore

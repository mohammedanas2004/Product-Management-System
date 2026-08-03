from qdrant_client import QdrantClient
from document_loader import get_loader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore
from langchain_mistralai import ChatMistralAI
from config import MISTRAL_API_KEY
from qdrant_client.http.models import Distance, VectorParams

embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
client = QdrantClient( path="./qdrant_data")
llm = ChatMistralAI(model="mistral-small-latest", api_key=MISTRAL_API_KEY)
def upload_document_to_qdrant(file_path: str):
    loader = get_loader(file_path)
    documents = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=100,)
    chunks = splitter.split_documents(documents)
    vector_store = QdrantVectorStore(client=client,collection_name="documents", embedding=embedding_model,)
    vector_store.add_documents(chunks)
    return len(chunks)
def get_retriever():
    collections = client.get_collections().collections
    if not any(c.name == "documents" for c in collections):
        client.create_collection(collection_name="documents",vectors_config=VectorParams( size=384, distance=Distance.COSINE,))
    vector_store = QdrantVectorStore( client=client, collection_name="documents",embedding=embedding_model)
    return vector_store.as_retriever(search_kwargs={"k": 3})
def get_llm():
    return llm
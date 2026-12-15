from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings


def split_transcript(transcript):

    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150)

    chunks = splitter.create_documents([transcript])

    return chunks


def get_embeddings():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings


def create_vector_store(chunks):

    embeddings = get_embeddings()

    vector_store = FAISS.from_documents(documents=chunks, embedding=embeddings)

    return vector_store

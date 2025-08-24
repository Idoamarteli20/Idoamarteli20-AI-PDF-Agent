import sys
from time import time
from database.chroma_client import CHROMA_CLIENT
from config import OLLAMA_CLIENT,OLLAMA_HOST,EMBEDDING,EMBEDDING_MODEL_NAME
import uuid
from chromadb.errors import NotFoundError
import re

def make_vector_db(chunks, collection_name):
    """
    Creates or retrieves a vector database collection from text chunks, generates embeddings,
    and adds the chunks with metadata and embeddings to the collection.

    Args:
        chunks (list): A list of document chunks, each containing `page_content` (text) and `metadata`.
        collection_name (str): The name for the vector database collection. It will be cleaned before use.

    Returns:
        chroma_collection: The vector database collection object after adding the documents.

    Raises:
        NotFoundError: If the collection does not exist when attempting to retrieve it (handled internally by creating a new one).

    Side Effects:
        - Pulls the embedding model "nomic-embed-text" via OLLAMA_CLIENT.
        - Generates unique UUIDs for each chunk.
        - Adds documents, their embeddings, and metadata to the Chroma collection.
        - Prints status messages and elapsed time.

    Example:
        chroma_collection = make_vector_db(chunks, "my_pdf_collection")


    """

    ollama_model = "nomic-embed-text"
    OLLAMA_CLIENT.pull(ollama_model)

    try:
        chroma_collection = CHROMA_CLIENT.get_collection(name=collection_name)
    except NotFoundError:
        chroma_collection = CHROMA_CLIENT.create_collection(name=collection_name)

    texts = [chunk.page_content for chunk in chunks]
    generated_ids = [str(uuid.uuid4()) for _ in texts]

    metadatas = [
        {**(chunk.metadata or {}), "chunk_id": cid}
        for chunk, cid in zip(chunks, generated_ids)
    ]

    embeddings = EMBEDDING.embed_documents(texts)

    chroma_collection.add(
        ids=generated_ids,
        documents=texts,
        metadatas=metadatas,
        embeddings=embeddings
    )


    return chroma_collection

def get_question_embedding(question: str) -> list[float]:
    """
    Converts a natural language question into a vector embedding using the embedding model.

    Args:
        question (str): The input question in plain English (or any supported language).

    Returns:
        list[float]: A list of floats representing the embedding vector of the question.

    Raises:
        Depends on the underlying `EMBEDDING.embed_query` implementation.
        May raise exceptions if the embedding model is not initialized or the input is invalid.
    """
    embedding_vector = EMBEDDING.embed_query(question)
    return embedding_vector













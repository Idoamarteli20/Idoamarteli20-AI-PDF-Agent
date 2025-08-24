import os
import sys
from chromadb import HttpClient
from config import OLLAMA_CLIENT,OLLAMA_HOST,CHROMADB_HOST,CHROMA_PORT,BASE_url,CHROMA_CLIENT


def connect_DB ():
    """
    Establishes a connection to the Chroma vector database using HTTP client
    with the configured host and port, and performs a heartbeat check to verify connectivity.

    Globals:
        CHROMADB_HOST (str): The hostname or IP address of the Chroma DB server.
        CHROMA_PORT (int or str): The port number of the Chroma DB server.

    Returns:
        None

    Raises:
        Exception: May raise connection-related exceptions if the server is unreachable
                   or heartbeat fails.

    Side Effects:
        Creates a `chroma_client` instance connected to the Chroma DB server.

    Example:
        connect_DB()
        Establishes connection to Chroma DB server
    """
    global CHROMADB_HOST, CHROMA_PORT
    chroma_client = HttpClient(CHROMADB_HOST,int(CHROMA_PORT))
    chroma_client.heartbeat()



def retrieve_relevant_chunks(embedding_vector: list[float]):
    """
    Searches through all vector collections to find and return the most relevant documents
    based on the similarity to the provided embedding vector.

    Args:
        embedding_vector (list[float]): The embedding vector representation of the query.

    Returns:
        dict or None: The search results from the most relevant collection, including
                      'metadatas', 'documents', and 'distances'. Returns None if no collections exist.

    Raises:
        Depends on CHROMA_CLIENT implementation; may raise exceptions if collections are inaccessible.

    """
    RELEVANT = float("inf")
    best_docs = None

    collection_infos = CHROMA_CLIENT.list_collections()

    for coll_info in collection_infos:
        name = coll_info.name
        coll = CHROMA_CLIENT.get_collection(name=name)

        results = coll.query(
            query_embeddings=[embedding_vector],
            include=["metadatas", "documents", "distances"]
        )

        distance = results["distances"][0][0]
        if distance < RELEVANT:
            RELEVANT = distance
            best_docs = results

    return best_docs



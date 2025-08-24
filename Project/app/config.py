import os
import pymongo
import ollama
from langchain_ollama import OllamaEmbeddings
from chromadb import Client as ChromaClient,HttpClient
from chromadb.config import Settings


UPLOAD_FOLDER = "/uploads"
# Ollama:
# The host address for the Ollama server, retrieved from environment variables.
# Defaults to "ollama:11434" if not set.
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "ollama:11434")
# The client instance used to interact with the Ollama API, initialized with the specified host.
OLLAMA_CLIENT = ollama.Client(host=OLLAMA_HOST)
# The embedding model interface used to convert text into vector representations.
# It uses the "nomic-embed-text" model hosted at the OLLAMA_HOST address.
EMBEDDING_MODEL_NAME = "nomic-embed-text"
EMBEDDING = OllamaEmbeddings(model=EMBEDDING_MODEL_NAME,base_url=OLLAMA_HOST)


# Mongo:
# MongoDB connection URI, default to local mongo instance
MONGO_URI = "mongodb://admin:password@mongo:27017/"




#ChromaDB:
CHROMADB_HOST = os.getenv("CHROMADB_HOST", "localhost") # ChromaDB server hostname, defaults to localhost
CHROMA_PORT = os.getenv("CHROMA_PORT", "8000") # ChromaDB server port, defaults to 8000
BASE_url = f"http://{CHROMADB_HOST}:{CHROMA_PORT}" # Base URL to connect to the ChromaDB server
CHROMA_CLIENT = HttpClient(BASE_url) # HTTP client instance for communicating with ChromaDB
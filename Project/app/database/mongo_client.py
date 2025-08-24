import sys
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from config import MONGO_URI

# MongoDB client for connecting to the server
MONGO_CLIENT = MongoClient(MONGO_URI)
# Reference to the specific database "mydatabase"
DB = MONGO_CLIENT["mydatabase"]
# Reference to the collection named "DATA" within the database
COLLECTION = DB["DATA"]



def connect_mongo():
    """
    Establishes a connection to the MongoDB server using the configured host and port,
    and performs a ping to verify connectivity.

    Globals:
        MONGO_HOST (str): The hostname or IP address of the MongoDB server.
        MONGO_PORT (int): The port number of the MongoDB server.

    Returns:
        mongo_client (MongoClient): A connected MongoDB client instance.

    Raises:
        ConnectionFailure: If the MongoDB server is unreachable or ping fails.

    Example:
        client = connect_mongo()
        db = client["mydatabase"]
    """
    global MONGO_CLIENT

    try:

        MONGO_CLIENT.admin.command("ping")
        return MONGO_CLIENT
    except ConnectionFailure as e:
        print(" Failed to connect to MongoDB:", e,file=sys.stderr)
        raise


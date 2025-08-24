from database.chroma_client import connect_DB
from flask import Flask
from flasgger import Swagger
from config import UPLOAD_FOLDER
import os
from database.mongo_client import connect_mongo
from api.endpoints import PDF_upload,Querry
from models import init_ollama_model

# Create a Flask application instance
app = Flask(__name__)

# Initialize Swagger for automatic API documentation generation
swagger = Swagger(app)

# Ensure the upload folder exists; create it if it doesn't
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Register the blueprint responsible for handling PDF uploads
app.register_blueprint(PDF_upload)

# Register the blueprint responsible for handling user questions (queries)
app.register_blueprint(Querry)

# Initialize the Ollama model (pulls base model, creates a customized model)
init_ollama_model()

# Entry point: only runs when the script is executed directly
if __name__ == "__main__":
    # Connect to the Chroma vector database
    connect_DB()
    # Connect to the MongoDB database
    connect_mongo()
    # Start the Flask development server, accessible from any host, on port 5000
    app.run(host="0.0.0.0", port=5000, debug=True)


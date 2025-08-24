import sys
from flask import Blueprint,request
import os
from utils.pdf_processor import load_pdf,extract_text,sanitize_name
from utils.embeddings import make_vector_db,get_question_embedding
from models import is_valid_text
from database.chroma_client import retrieve_relevant_chunks
from rag.prompt_templates import create_detailed_prompt
from rag.chain import ask_ollama
from rag.output_parser import parse_and_validate_llm_output
from utils.logging import log_query
import time



NAME : str = ''
F_NAME : str = ''
PDF_upload = Blueprint('PDF_upload', __name__)

@PDF_upload.route('/upload', methods=['POST'])
def upload_file():
    """
   Please upload PDF file
    ---
    tags:
      - 1. PDF file
    consumes:
      - multipart/form-data
    parameters:
      - name: file
        in: formData
        type: file
        required: true
        description: The PDF file to upload
    responses:
      200:
        description: File uploaded successfully

        400:
            description: No file uploaded
    """
    # Declare global variables to be modified within the function
    global DATA, CHUNKS, VECTOR_DB,NAME,NAME

    # Get the uploaded file from the POST request
    uploaded_file = request.files.get('file')

    if uploaded_file:
        # Original file name (e.g., "document.pdf")
        F_NAME = f'{uploaded_file.filename}'

        # Sanitized file name used for saving (replaces spaces or special characters)
        NAME = sanitize_name(F_NAME)

        # Full path where the file will be saved (e.g., "uploads/document.pdf")
        save_path = os.path.join("uploads", NAME)

        # Ensure the directory exists before saving
        os.makedirs(os.path.dirname(save_path), exist_ok=True)

        # Save the uploaded file to the server
        uploaded_file.save(save_path)
        print("Starting Upload...",file=sys.stderr)

        # Load the PDF contents into memory (e.g., as raw bytes or structured data)
        DATA = load_pdf(save_path)
        print("Extracting...",file=sys.stderr)

        # Extract textual content from the loaded PDF
        CHUNKS = extract_text(DATA)
        print("Divide to chunks",file=sys.stderr)

        # Build a vector database from the extracted text chunks
        VECTOR_DB = make_vector_db(CHUNKS,NAME)
        print("DONE divide",file=sys.stderr)

        return f"PDF has saved: {uploaded_file.filename}", 200

    # Return error message if no file was uploaded
    return "No file uploaded", 400


Querry = Blueprint('Querry',__name__)
@Querry.route('/query', methods=['POST'])
def QUERRY():
    """
    Please insert a questiton

    ---
    tags:
      - 2. Ask
    consumes:
      - application/x-www-form-urlencoded
    parameters:
      - name: query
        in: formData
        type: string
        required: true
        description: Write your question here
    responses:
      200:
        description: The answer from the model
      400:
        description: Missing or invalid 'query' parameter

    """

    start_time = time.time()

    # Get the user's input query from the form data
    question = request.form.get('query')


    # Validate the query text using a custom validation function
    if not is_valid_text({"question" : question}):
        return "The QUERRY is not valid"
    print("EMBEDDING...",file=sys.stderr)

    # Generate an embedding vector representation of the query
    VECTOR_QUERRY = get_question_embedding(question)
    print("Find relevant collection...", file=sys.stderr)


    # Retrieve chunks of text from the database that are most relevant to the query
    RELEVANT_COLLECTION = retrieve_relevant_chunks(VECTOR_QUERRY)



    context = "\n\n".join(
        doc.strip() for doc_list in RELEVANT_COLLECTION["documents"] for doc in doc_list
    )
    print("Finding prompt method...", file=sys.stderr)


    # Create a detailed prompt using the question, context, and file name (F_NAME is global)
    PROMPT = create_detailed_prompt(question,context,F_NAME)




    # Send the prompt to the language model and get a raw answer
    ANSWER = ask_ollama(PROMPT)
    print("Looking for answer...", file=sys.stderr)

    # Parse and validate the answer returned by the model
    ANSWER = parse_and_validate_llm_output(ANSWER)
    print("Insert to log's Database (MongoDB)", file=sys.stderr)

    # Log the query, retrieved context, and final answer to MongoDB
    log_query(question,RELEVANT_COLLECTION,ANSWER)

    # Return the final validated answer to the user
    end_time = time.time()
    end_time =  end_time - start_time
    print(end_time, file=sys.stderr)
    return ANSWER


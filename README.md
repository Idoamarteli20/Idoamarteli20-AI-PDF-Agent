## 



Document Question Answering-

This project is a backend API that allows users to upload PDF files, extract their content, and ask questions about the
documents using a local language model (via Ollama). The system returns contextually relevant answers based on the
content of the uploaded file or the model’s prior knowledge.

Features:

1. Upload PDF documents via REST API.
2. Extract and chunk PDF text into manageable sections.
3. Embed document chunks using embedding models .
4. Store embeddings in a Chroma vector store (in-memory or persistent).
5. Query relevant chunks based on semantic similarity to the user's question.
6. Generate a detailed prompt including context and question.
7. Call a local language model (via Ollama) to get the final answer
8. Return the answer and citation to the user

Prompt Template Behavior:

1. Tries to answer using the context extracted from the PDF
2. If context is missing, it can answer from the model's general knowledge
3. If general knowledge is used, the model is instructed to clearly state this

Technologies Used:
Python
Flask
ChromaDB
MongoDB
MongoExpress
Ollama — Local Large Language Model (LLM) serving and inference
Swagger / Flasgger — API documentation



Usage:
Start the project:

1. Run the Docker Compose setup to start all services: Flask, MongoDB, MongoExpress, ChromaDB, and Ollama.
2. Upload PDF documents:

* Send a POST request to http://localhost:5000/apidocs.
* Upload one or multiple PDF research papers.
* The server will process the PDF, extract text, chunk it, and save embeddings.

3. Ask questions:

* Send a POST request http://localhost:5000/apidocs.
* Use application/x-www-form-urlencoded content type with a query field containing your question text.
* The system searches relevant document chunks and returns an answer referencing the source files.

4. View logs:

* Access Mongo Express UI at http://localhost:8081 (default port) to browse saved queries and responses stored in MongoDB.

Example Flow:
User uploads report.pdf
Backend extracts and stores text chunks
User asks: "What is the revenue mentioned in the report?"
System finds relevant chunks, builds a prompt, and gets an answer from Ollama
Response is returned along with the file name as source



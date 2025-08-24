import re
from langchain_community.document_loaders import UnstructuredPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def sanitize_name(filename: str) -> str:
    """
    Sanitizes a filename by removing its extension and replacing any characters
    that are not letters, digits, dots, underscores, or hyphens with underscores.
    Also trims leading and trailing underscores.

    Args:
        filename (str): The original filename, possibly including an extension.

    Returns:
        str: The sanitized filename without extension, safe for use as a file or directory name.

    Example:
        sanitize_name("my file@2023.pdf")
        'my_file_2023'
    """
    name = filename.rsplit('.', 1)[0]
    name = re.sub(r'[^a-zA-Z0-9._-]', '_', name)
    name = name.strip('_')


    if len(name) < 3:
        name = (name + "aaa")[:3]


    if not re.match(r'^[a-zA-Z0-9]', name):
        name = 'a' + name[1:] if len(name) > 1 else 'a' + name


    if not re.match(r'.*[a-zA-Z0-9]$', name):
        name = name[:-1] + 'z' if len(name) > 1 else name + 'z'

    return name



def load_pdf(doc_path):
    """
    Loads and extracts the content of a PDF file from the given file path using UnstructuredPDFLoader.

    Args:
        doc_path (str): The path to the PDF file to load.

    Returns:
        data: The extracted content/data from the PDF file.
              The exact type depends on the loader's implementation.

    Example:
        data = load_pdf("uploads/document.pdf")
    """
    loader = UnstructuredPDFLoader(file_path=doc_path)
    data = loader.load()
    return data


def extract_text(data):
    """
    Splits the input documents into smaller text chunks with overlap, and tags each chunk with a unique ID.

    Args:
        data (list): A list of documents or data structures containing text to be split.

    Returns:
        list: A list of chunked documents, each with metadata containing a unique 'cid' identifier.

    Side Effects:
        Adds a "cid" metadata field to each chunk in the format "chunk_{index}".

    """
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1200, chunk_overlap=300)
    chunks = text_splitter.split_documents(data)
    for i, doc in enumerate(chunks):
        doc.metadata["cid"] = f"chunk_{i}"
    return chunks
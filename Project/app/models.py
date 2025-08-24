from pydantic import BaseModel, ValidationError, constr
from config import OLLAMA_CLIENT

def init_ollama_model():
    """
    Initializes the Ollama language model environment by:
    1. Pulling the base model 'llama2' from the local/remote repository.
    2. Creating a custom model named 'My_LLM' with specific system instructions
       and parameters (e.g., low temperature for deterministic output).

    This function should be called once at the start of the application
    to ensure the custom model is available for future inference.

    Prints progress and error messages to the console.

    Raises:
        Prints the exception if any error occurs during model pull or creation.
    """
    try:
        print("[Ollama] Pulling model...")
        OLLAMA_CLIENT.pull("llama2")

        print("[Ollama] Creating custom model...")
        OLLAMA_CLIENT.create(
            model="My_LLM",
            from_="llama2",
            system="You are a careful and knowledgeable AI assistant. Only answer if you are sure. otherwise say you don’t know.",
            parameters={"temperature": 0.2}
        )

        print("[Ollama] Initialization complete.")
    except Exception as e:
        print(f"[Ollama] Initialization failed: {e}")

class QuestionRequest(BaseModel):
    """
    Data model for validating a question input using Pydantic.

    Attributes:
        question (constrained string):
            A string representing the question, with automatic whitespace stripping.
            Must have a minimum length of 5 characters and a maximum length of 500 characters.
    """

    question: constr(strip_whitespace=True, min_length=5, max_length=500)

def is_valid_text(question_data: dict) -> bool:
    """
    Validates whether the given question data matches the required schema.

    This function attempts to create a `QuestionRequest` object from the provided data.
    If validation fails (e.g., the question is too short or too long), a `ValidationError`
    is raised and caught, returning False.

    Args:
        question_data (dict):
            A dictionary containing a key "question" with the text to validate.

    Returns:
        bool:
            True if the question is valid according to `QuestionRequest`, False otherwise.

    Example:
        is_valid_text({"question": "What is AI?"})
        True

        is_valid_text({"question": "Hi"})
        False
    """
    try:
        _ = QuestionRequest(**question_data)
        return True
    except ValidationError:
        return False






















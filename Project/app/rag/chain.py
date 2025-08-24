from platform import system
from config import OLLAMA_CLIENT


def ask_ollama(prompt: str):
    """
    Sends a prompt to the Ollama language model and returns the model's response.

    The function ensures the base model 'llama2' is pulled, creates a custom model
    named 'My_LLM' with specific system instructions and parameters, then sends the
    user prompt to the model and returns the generated answer.

    Args:
        prompt (str): The text prompt to send to the language model.

    Returns:
        str: The content of the model's response message.
             If an exception occurs, returns a string with the error message.

    """

    try:
        response = OLLAMA_CLIENT.chat(
            model="My_LLM",
            messages=[{"role": "user", "content": prompt}],
            stream=False
        )
        return response['message']['content']
    except Exception as e:
        return f"Error: {e}"

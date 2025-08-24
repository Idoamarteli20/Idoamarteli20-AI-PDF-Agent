import re


def parse_and_validate_llm_output(response: str):
    """
    Parses and validates the output from a language model (LLM) response.

    The function trims whitespace, checks for empty or irrelevant output,
    and detects common error indicators such as 'error', 'traceback', or 'exception'.
    If errors are detected or output is invalid, returns an appropriate error message or dictionary.
    Otherwise, returns a cleaned and well-formatted response string.

    Args:
        response (str): The raw response string returned by the language model.

    Returns:
        str or dict:
            - If valid, returns a cleaned string response with trimmed lines.
            - If invalid or error detected, returns either:
                - A dict with keys "valid" (False), "reason" (str), and "content" (original response), or
                - A string error message indicating irrelevance.


    """

    cleaned_output = response.strip()

    if not cleaned_output:
        return {"valid": False, "reason": "Empty output", "content": response}

    if not isinstance(response, str) or not response.strip():
        return "The Answer is not relevant"

    if re.search(r'error|traceback|exception', cleaned_output.lower()):
        return {
            "valid": False,
            "reason": "Output contains error message or stack trace",
            "content": response
        }


    clean_response = response.strip()
    clean_response = "\n".join(line.strip() for line in clean_response.splitlines() if line.strip())

    return clean_response


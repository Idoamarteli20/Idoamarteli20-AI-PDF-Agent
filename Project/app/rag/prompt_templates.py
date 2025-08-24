def create_detailed_prompt(question: str, context: str, file_name: str) -> str:
    """
    Creates a concise and accurate prompt for a language model, emphasizing reliable answers
    based on provided context and verified knowledge.

    Args:
        question (str): The question to be answered.
        context (str): The relevant context to be used to answer the question.
        file_name (str): The name of the source document.

    Returns:
        str: A detailed prompt intended for a language model.
    """

    prompt = f"""
    You are a careful and knowledgeable AI assistant.

    1. First, answer the question using the provided context below, searching carefully.
    2. If the answer is not explicitly stated, you can use general knowledge and reasoning.
    3. If you are using information not found in the context Clearly mention it.
    4. Always answer in the same language as the question.
    5. This is the file name: "{file_name}"cyou can use it.

    Context from "{file_name}":
    {context}

    Question:
    {question}

    Format:
    Answer: <your answer here>

    Source: {file_name}
        """


    return prompt.strip()
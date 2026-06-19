import google.generativeai as genai
import json
import re

def generate_flashcards(text: str, api_key: str, num_cards: int = 10) -> list:
    """
    Sends the text to Gemini and asks it to generate flashcards.
    Returns a list of dictionaries: [{"question": "...", "answer": "..."}, ...]
    """
    if not api_key:
        raise ValueError("API Key is missing.")

    # Configure the Gemini API
    genai.configure(api_key=api_key)
    
    # We will use the standard gemini-1.5-flash model for fast processing
    model = genai.GenerativeModel('gemini-1.5-flash')

    prompt = f"""
    You are an expert tutor. I am going to provide you with some study notes/text.
    I want you to extract the {num_cards} most important facts, definitions, or concepts from this text and turn them into Flashcards.
    
    You MUST format your response ONLY as a valid JSON array of objects.
    Do not include markdown blocks like ```json or any other text. Just the raw JSON.
    Each object must have exactly two keys: "question" and "answer".
    
    Example format:
    [
      {{"question": "What is the powerhouse of the cell?", "answer": "Mitochondria"}},
      {{"question": "Who developed the theory of relativity?", "answer": "Albert Einstein"}}
    ]

    Here is the text to analyze:
    ---
    {text}
    ---
    """

    response = model.generate_content(prompt)
    response_text = response.text.strip()
    
    # Clean up the response in case the LLM wrapped it in markdown code blocks
    response_text = re.sub(r'^```json\s*', '', response_text)
    response_text = re.sub(r'^```\s*', '', response_text)
    response_text = re.sub(r'\s*```$', '', response_text)

    try:
        flashcards = json.loads(response_text)
        return flashcards
    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to parse the AI response. It might not be valid JSON. Raw response: {response_text}")

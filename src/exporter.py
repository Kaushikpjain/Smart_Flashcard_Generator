import pandas as pd
import io

def generate_csv(flashcards: list) -> str:
    """
    Takes a list of flashcard dictionaries and returns a CSV formatted string.
    Suitable for downloading and importing into Anki/Quizlet.
    """
    df = pd.DataFrame(flashcards)
    
    # Ensure columns are exactly 'question' and 'answer'
    if not {'question', 'answer'}.issubset(df.columns):
        raise ValueError("Flashcard data is missing required 'question' or 'answer' fields.")
    
    # We don't want the index, and we use a comma separator. 
    # Anki handles standard CSVs well if they don't have headers sometimes, 
    # but we'll include headers for clarity. The user can ignore row 1 in Anki.
    csv_buffer = io.StringIO()
    df.to_csv(csv_buffer, index=False, columns=["question", "answer"], header=False)
    
    return csv_buffer.getvalue()

# Smart Flashcard Generator

An AI-powered tool that automatically generates Q&A flashcards from your study notes or textbook PDFs, ready to be exported directly to Anki or Quizlet!

## Setup Instructions

1. Clone the repository.
2. Ensure you have Python installed.
3. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # Or `venv\Scripts\activate` on Windows
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Get a Google Gemini API Key from [Google AI Studio](https://aistudio.google.com/).
6. Create a `.env` file in the root directory and add your key:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```
7. Run the application:
   ```bash
   streamlit run app.py
   ```

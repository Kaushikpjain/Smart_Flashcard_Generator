import streamlit as st
import os
from dotenv import load_dotenv

from src.file_parser import parse_file
from src.ai_processor import generate_flashcards
from src.exporter import generate_csv

# Load environment variables (like GEMINI_API_KEY if present in .env)
load_dotenv()

st.set_page_config(page_title="Smart Flashcard Generator", page_icon="🧠", layout="centered")

st.title("🧠 Smart Flashcard Generator")
st.markdown("Upload your study notes or textbook PDF, and let AI generate Anki-ready flashcards for you!")

# --- Sidebar for Config ---
st.sidebar.header("Configuration ⚙️")
api_key = st.sidebar.text_input("Google Gemini API Key", type="password", value=os.getenv("GEMINI_API_KEY", ""))
st.sidebar.markdown("[Get your API Key here](https://aistudio.google.com/)")

num_cards = st.sidebar.slider("Number of flashcards to generate", min_value=5, max_value=50, value=10, step=5)

# --- Main Area ---
uploaded_file = st.file_uploader("Upload your notes (.txt or .pdf)", type=["txt", "pdf"])

if uploaded_file is not None:
    if st.button("Generate Flashcards 🚀"):
        if not api_key:
            st.error("Please enter your Google Gemini API Key in the sidebar.")
        else:
            with st.spinner("Extracting text and generating flashcards... This might take a minute."):
                try:
                    # 1. Parse File
                    text_content = parse_file(uploaded_file)
                    
                    if not text_content.strip():
                        st.error("The uploaded file appears to be empty or unreadable.")
                        st.stop()
                        
                    # 2. Generate Flashcards via AI
                    # To prevent hitting context limits, if text is massive, we should ideally chunk it.
                    # For this lightweight app, we will take the first 100,000 characters.
                    text_to_process = text_content[:100000] 
                    
                    flashcards = generate_flashcards(text_to_process, api_key, num_cards)
                    
                    if not flashcards:
                        st.warning("No flashcards were generated. Please try a different file.")
                    else:
                        st.success(f"Successfully generated {len(flashcards)} flashcards!")
                        
                        # Store in session state so it survives re-renders
                        st.session_state['flashcards'] = flashcards
                        
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")

# --- Display & Export ---
if 'flashcards' in st.session_state:
    st.markdown("### Your Flashcards")
    
    for i, fc in enumerate(st.session_state['flashcards']):
        with st.expander(f"Question {i+1}: {fc['question']}"):
            st.write(f"**Answer:** {fc['answer']}")
            
    # Generate CSV
    csv_data = generate_csv(st.session_state['flashcards'])
    
    st.download_button(
        label="Download as CSV for Anki/Quizlet 📥",
        data=csv_data,
        file_name="flashcards.csv",
        mime="text/csv",
    )

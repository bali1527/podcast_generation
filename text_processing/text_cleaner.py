import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini client
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

def clean_text_with_llm(raw_text):
    """
    Uses Google Gemini to clean and format text.
    """
    if not raw_text or len(raw_text.strip()) == 0:
        return ""

    prompt = f"""
    Clean and format the following text for readability:
    - Remove unnecessary line breaks and symbols
    - Keep correct sentence structure
    - Preserve headings and paragraphs
    - Do not summarize or remove important content.

    Text:
    {raw_text}
    """

    # Use Gemini model
    model = genai.GenerativeModel("gemini-flash-latest")

    response = model.generate_content(prompt)

    # Safely extract the response text
    cleaned_text = response.text.strip() if response.text else ""

    return cleaned_text

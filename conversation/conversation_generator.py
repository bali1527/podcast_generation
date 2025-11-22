import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

def generate_conversation(cleaned_text):
    """
    Converts input text into a two-person educational conversation
    between a professor and a student, using Google Gemini.
    """
    if not cleaned_text or len(cleaned_text.strip()) == 0:
        return ""

    prompt = f"""
Create a realistic, educational conversation 
between:
- Person 1: a professional male speaker
- Person 2: another professional male speaker

Base it entirely on the following text:
{cleaned_text}

The conversation should sound natural, easy to follow,
— like a podcast discussion.
"""
   # Use Gemini model
    model = genai.GenerativeModel("gemini-flash-latest")

    response = model.generate_content(prompt)

    # Safely extract text
    conversation = response.text.strip() if response.text else ""

    return conversation

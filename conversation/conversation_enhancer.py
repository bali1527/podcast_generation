import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

def enhance_conversation(conversation_text):
    """
    Enhances the generated conversation for smooth, natural,
    and podcast-quality flow using Google Gemini.
    """
    if not conversation_text or len(conversation_text.strip()) == 0:
        return ""

    prompt = f"""
    Enhance the following conversation to sound smooth, natural,
    and podcast-ready. Keep the meaning, tone, and speaker labels
    (like Person 1, Person 2) the same, but make the flow engaging
    and conversational.

    Conversation:
    {conversation_text}
    """

    # Use Gemini model
    model = genai.GenerativeModel("gemini-flash-latest")

    response = model.generate_content(prompt)

    # Extract the text output safely
    enhanced_conversation = response.text.strip() if response.text else ""

    return enhanced_conversation

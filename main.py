import os
# Load environment variables from .env (if present) before importing modules
from dotenv import load_dotenv
load_dotenv()

from text_processing.text_extractor import extract_text_from_pdf
from text_processing.text_cleaner import clean_text_with_llm
from conversation.conversation_generator import generate_conversation
from conversation.conversation_enhancer import enhance_conversation
from audio.audio_generator import generate_audio

# ==============================
# CONFIGURATION
# ==============================
UPLOADS_DIR = "uploads"
os.makedirs(UPLOADS_DIR, exist_ok=True)

ELEVEN_KEY = os.environ.get("ELEVENLABS_API_KEY")

VOICE1 = "21m00Tcm4TlvDq8ikWAM"  # example: Rachel
VOICE2 = "AZnzlk1XvdvUeBnXmlld"  # example: Domi

# ==============================
# MAIN PROCESS
# ==============================
pdf_file = os.path.join(UPLOADS_DIR, "sample.pdf")

if not os.path.exists(pdf_file):
    # Try to fall back to any PDF present in the uploads directory
    candidates = [f for f in os.listdir(UPLOADS_DIR) if f.lower().endswith('.pdf')]
    if candidates:
        pdf_file = os.path.join(UPLOADS_DIR, candidates[0])
        print(f"Using PDF found in uploads: {pdf_file}")
    else:
        raise FileNotFoundError(f"❌ PDF not found in uploads folder: {pdf_file}")

# Step 1: Extract
raw_text = extract_text_from_pdf(pdf_file)

# Step 2: Clean
cleaned_text = clean_text_with_llm(raw_text)

# Step 3: Generate conversation
conversation = generate_conversation(cleaned_text)

print("--- Generated conversation (preview) ---")
print((conversation[:1000] + '...') if len(conversation) > 1000 else conversation)
print("--- end preview ---")

# Step 4: Enhance
enhanced_conversation = enhance_conversation(conversation)

print("--- Enhanced conversation (preview) ---")
print((enhanced_conversation[:1000] + '...') if len(enhanced_conversation) > 1000 else enhanced_conversation)
print("--- end preview ---")

# Step 5: Generate Audio
if not ELEVEN_KEY:
    print("⚠️ Warning: ELEVENLABS_API_KEY not set in environment")
    
final_audio = generate_audio(
    enhanced_conversation,
    eleven_key=ELEVEN_KEY,
    voice1_id=VOICE1,
    voice2_id=VOICE2
)

print(f"✅ Podcast generated successfully: {final_audio}")

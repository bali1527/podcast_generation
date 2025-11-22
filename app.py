# app.py
import os
import time
import streamlit as st
from dotenv import load_dotenv

# Load .env (so streamlit run also reads keys)
load_dotenv()

# Import your project modules
from text_processing.text_extractor import extract_text_from_pdf
from text_processing.text_cleaner import clean_text_with_llm
from conversation.conversation_generator import generate_conversation
from conversation.conversation_enhancer import enhance_conversation
from audio.audio_generator import generate_audio  # your audio_generation.py

# Ensure these directories exist
UPLOADS_DIR = "uploads"
os.makedirs(UPLOADS_DIR, exist_ok=True)
os.makedirs("output_audio", exist_ok=True)

st.set_page_config(page_title="Podcast Generator", layout="wide")

st.title("🎙️ Podcast Generator ")
st.markdown(
    "Upload a PDF, let me clean & generate a two-person conversation, "
    "enhance it, and convert to audio (two voices)."
)



# Upload PDF
st.header("Upload PDF")
uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])

if uploaded_file:
    saved_path = os.path.join(UPLOADS_DIR, uploaded_file.name)
    # Save uploaded file
    with open(saved_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.success(f"Saved to `{saved_path}`")
    st.info("Proceed to extract & generate conversation below.")

# Controls
st.header("Pipeline & Preview")
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Pipeline")
    start_generation = st.button("🚀 Run Full Podcast Pipeline")

with col2:
    st.subheader("Options")
    preview_lines = st.number_input("Preview characters of generated conversation", min_value=200, max_value=20000, value=1200, step=200)
    auto_play = st.checkbox("Auto-play audio after generation", value=True)

# Display logs
log = st.empty()

# Hold pipeline outputs in session state so user can edit before TTS
if "raw_text" not in st.session_state:
    st.session_state.raw_text = ""
if "cleaned_text" not in st.session_state:
    st.session_state.cleaned_text = ""
if "conversation" not in st.session_state:
    st.session_state.conversation = ""
if "enhanced" not in st.session_state:
    st.session_state.enhanced = ""
if "audio_path" not in st.session_state:
    st.session_state.audio_path = None

def run_pipeline(pdf_path):
    try:
        # Step 1: Extract
        log.info("📥 Extracting text from PDF...")
        raw = extract_text_from_pdf(pdf_path)
        st.session_state.raw_text = raw

        # Step 2: Clean
        log.info("🧹 Cleaning text...")
        cleaned = clean_text_with_llm(raw)
        st.session_state.cleaned_text = cleaned

        # Step 3: Generate conversation
        log.info("🗣 Generating conversation...")
        conv = generate_conversation(cleaned)
        st.session_state.conversation = conv

        # Step 4: Enhance
        log.info("✨ Enhancing conversation for podcast flow...")
        enhanced = enhance_conversation(conv)
        st.session_state.enhanced = enhanced

        log.success("✅ Pipeline complete. You can preview and edit the conversation below.")
    except Exception as e:
        log.error(f"Error during pipeline: {e}")
        raise

# Run pipeline when user clicks button and a file exists
if start_generation:
    if not uploaded_file:
        st.error("Please upload a PDF first.")
    else:
        pdf_path = os.path.join(UPLOADS_DIR, uploaded_file.name)
        with st.spinner("Running pipeline..."):
            run_pipeline(pdf_path)

# Show extracted and cleaned previews and allow edit before TTS
st.subheader("Extracted text (preview)")
st.text_area("Raw extracted text", value=st.session_state.raw_text[:1000], height=120)

st.subheader("Cleaned text (preview)")
st.text_area("cleaned text", value=st.session_state.cleaned_text[:1000], height=120)

st.subheader("Generated conversation (editable)")
edited_conv = st.text_area(
    "You can edit this conversation before generating audio (keep Person 1 / Person 2 labels).",
    value=st.session_state.enhanced or st.session_state.conversation,
    height=320
)
# Save edited conversation back to session_state
st.session_state.enhanced = edited_conv

# Button to generate audio
st.header("Generate Audio")
colA, colB = st.columns([1, 3])
with colA:
    gen_audio_btn = st.button("Generate Audio from Conversation")
with colB:
    st.write("After audio generation, you'll be able to play and download the file.")

if gen_audio_btn:
    if not st.session_state.enhanced:
        st.error("No conversation text available. Run pipeline first.")
    else:
        with st.spinner("Generating audio ..."):
            try:
                final_path = generate_audio(st.session_state.enhanced)
                st.session_state.audio_path = final_path
                st.success(f"Audio generated: {final_path}")
            except Exception as e:
                st.error(f"Error generating audio: {e}")

# Playback and download
if st.session_state.audio_path:
    st.header("Playback & Download")
    audio_file = st.session_state.audio_path
    try:
        st.audio(audio_file)
        with open(audio_file, "rb") as f:
            audio_bytes = f.read()
            st.download_button("Download Podcast (MP3)", data=audio_bytes, file_name=os.path.basename(audio_file), mime="audio/mpeg")
        if auto_play:
            # small client-side hint: st.audio already provides play
            pass
    except Exception as e:
        st.error(f"Cannot load audio file: {e}")

st.markdown("---")
